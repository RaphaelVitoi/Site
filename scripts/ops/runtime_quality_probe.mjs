/**
 * Runtime quality probe for the canonical Chrome Dev CDP instance.
 *
 * This is deliberately a probe, not a browser launcher: it connects only to a
 * loopback CDP endpoint supplied by the PowerShell gate, opens one temporary
 * tab, gathers browser-native observations, then closes that tab.  A metric
 * that cannot be observed is returned as null rather than estimated.
 */
import process from "node:process";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const axeSource = require("axe-core").source;

function argument(name) {
  const index = process.argv.indexOf(name);
  return index === -1 ? null : process.argv[index + 1] ?? null;
}

const cdpEndpoint = argument("--cdp");
const targetUrl = argument("--url");
const debug = process.argv.includes("--debug");

// AMOSTRAGEM DECLARADA (2026-12-07). Medido no mesmo alvo e na mesma maquina:
// a PRIMEIRA navegacao apos idle deu TTFB 11032 ms em :9223 e 644 ms em :9226,
// enquanto as quatro seguintes deram 128-304 ms e 155-198 ms. O curl reproduziu
// o padrao (0,73 s na primeira, ~0,16 s nas seguintes). Uma unica navegacao
// media o custo de aquecimento do instrumento, nao o comportamento do app.
// Nenhuma amostra e descartada: todas vao para `samples`, e o veredito usa a
// MEDIANA -- estatistica robusta que nao e "melhor amostra" nem media escondida.
const samplesRequestedRaw = argument("--samples") ?? "1";
const samplesRequested = Number(samplesRequestedRaw);
if (!Number.isInteger(samplesRequested) || samplesRequested < 1 || samplesRequested > 10) {
  throw new Error("--samples deve ser um inteiro entre 1 e 10.");
}

function median(values) {
  const finitos = values
    .filter((value) => typeof value === "number" && Number.isFinite(value))
    .sort((a, b) => a - b);
  if (finitos.length === 0) return null;
  const meio = Math.floor(finitos.length / 2);
  return finitos.length % 2 === 1 ? finitos[meio] : (finitos[meio - 1] + finitos[meio]) / 2;
}

function trace(stage) {
  if (debug) process.stderr.write(`[runtime-quality-probe] ${stage}\n`);
}

if (!cdpEndpoint || !targetUrl) {
  throw new Error("Uso: node runtime_quality_probe.mjs --cdp <endpoint> --url <url>");
}

const target = new URL(targetUrl);
if (!["localhost", "127.0.0.1", "[::1]"].includes(target.hostname)) {
  throw new Error("O probe aceita somente um alvo loopback local.");
}

class NativeCdp {
  constructor(webSocketUrl) {
    this.webSocketUrl = webSocketUrl;
    this.nextId = 1;
    this.pending = new Map();
    this.events = [];
    this.waiters = [];
    this.socket = null;
  }

  async connect() {
    await new Promise((resolve, reject) => {
      const timeout = setTimeout(() => reject(new Error("CDP WebSocket connection timeout.")), 10_000);
      this.socket = new WebSocket(this.webSocketUrl);
      this.socket.onopen = () => {
        clearTimeout(timeout);
        resolve();
      };
      this.socket.onerror = () => {
        clearTimeout(timeout);
        reject(new Error("CDP WebSocket connection failed."));
      };
      this.socket.onmessage = (event) => this.receive(JSON.parse(event.data));
    });
  }

  receive(message) {
    if (message.id) {
      const pending = this.pending.get(message.id);
      if (!pending) return;
      this.pending.delete(message.id);
      if (message.error) pending.reject(new Error(`${message.error.code}: ${message.error.message}`));
      else pending.resolve(message.result ?? {});
      return;
    }

    const waiterIndex = this.waiters.findIndex(
      (waiter) => waiter.method === message.method && waiter.sessionId === message.sessionId,
    );
    if (waiterIndex >= 0) {
      const [waiter] = this.waiters.splice(waiterIndex, 1);
      waiter.resolve(message.params ?? {});
    } else {
      this.events.push(message);
    }
  }

  send(method, params = {}, sessionId = undefined) {
    const id = this.nextId++;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.socket.send(JSON.stringify({ id, method, params, ...(sessionId ? { sessionId } : {}) }));
    });
  }

  waitFor(method, sessionId) {
    const existing = this.events.findIndex((event) => event.method === method && event.sessionId === sessionId);
    if (existing >= 0) return Promise.resolve(this.events.splice(existing, 1)[0].params ?? {});
    return new Promise((resolve, reject) => {
      const timeout = setTimeout(() => {
        const index = this.waiters.findIndex((waiter) => waiter.resolve === resolve);
        if (index >= 0) this.waiters.splice(index, 1);
        reject(new Error(`Timeout esperando evento CDP ${method}.`));
      }, 20_000);
      this.waiters.push({ method, sessionId, resolve: (value) => { clearTimeout(timeout); resolve(value); } });
    });
  }

  close() {
    this.socket?.close();
  }
}

const observerSource = `(() => {
  const measurements = { cls: 0, inp: null, lcp: null, longTask: null };
  const observe = (type, callback, extra = {}) => {
    try { new PerformanceObserver((entries) => callback(entries.getEntries())).observe({ type, buffered: true, ...extra }); } catch {}
  };
  const recordEventDuration = (entries) => {
    for (const entry of entries) {
      measurements.inp = measurements.inp === null ? entry.duration : Math.max(measurements.inp, entry.duration);
    }
  };
  observe('largest-contentful-paint', (entries) => { const last = entries.at(-1); if (last) measurements.lcp = last.startTime; });
  observe('layout-shift', (entries) => { for (const entry of entries) if (!entry.hadRecentInput) measurements.cls += entry.value; });
  observe('event', recordEventDuration, { durationThreshold: 0 });
  observe('first-input', recordEventDuration);
  observe('longtask', (entries) => { for (const entry of entries) measurements.longTask = (measurements.longTask ?? 0) + Math.max(0, entry.duration - 50); });
  window.__sotaRuntimeQuality = measurements;
})();`;

async function browserWebSocketUrl(endpoint) {
  if (endpoint.startsWith("ws:")) return endpoint;
  const versionUrl = new URL("/json/version", endpoint).toString();
  const version = await fetch(versionUrl).then((response) => {
    if (!response.ok) throw new Error(`CDP version endpoint returned ${response.status}.`);
    return response.json();
  });
  if (!version.webSocketDebuggerUrl) throw new Error("CDP nao retornou webSocketDebuggerUrl.");
  return version.webSocketDebuggerUrl;
}

async function runtimeValue(client, sessionId, expression) {
  const response = await client.send(
    "Runtime.evaluate",
    { expression, awaitPromise: true, returnByValue: true },
    sessionId,
  );
  if (response.exceptionDetails) throw new Error(`Runtime.evaluate: ${response.exceptionDetails.text ?? "exception"}`);
  return response.result.value;
}

async function confirmarDocumento(client, sessionId, target) {
  const identidade = await runtimeValue(client, sessionId, `(() => ({
    href: document.location.href,
    erroChrome: document.querySelector('#main-frame-error') !== null,
    titulo: document.title,
  }))()`);
  if (identidade.erroChrome) {
    throw new Error(
      `O documento medido e a pagina de erro do Chrome, nao ${targetUrl} ` +
        `(titulo: ${identidade.titulo}). Restabeleca o frontend antes de auditar.`
    );
  }
  const obtido = new URL(identidade.href);
  if (obtido.origin !== target.origin) {
    throw new Error(
      `O documento medido esta em ${obtido.origin}, e o alvo declarado e ` +
        `${target.origin}. Portao que nao confirma o que auditou nao mede nada.`
    );
  }
}

async function medirInteracao(client, sessionId) {
  const pontoInerte = await runtimeValue(client, sessionId, `(() => {
    const seletorInterativo = 'a, button, input, select, textarea, summary, [role="button"], [tabindex]';
    const candidatos = [[1, 1], [12, 12], [24, 120], [Math.floor(window.innerWidth * 0.5), 16]];
    for (const [x, y] of candidatos) {
      const el = document.elementFromPoint(x, y);
      if (el && !el.closest(seletorInterativo)) return { x, y };
    }
    return null;
  })()`);
  if (!pontoInerte) return;
  await client.send("Input.dispatchMouseEvent", { type: "mouseMoved", ...pontoInerte }, sessionId);
  await client.send(
    "Input.dispatchMouseEvent",
    { type: "mousePressed", ...pontoInerte, button: "left", clickCount: 1 },
    sessionId,
  );
  await client.send(
    "Input.dispatchMouseEvent",
    { type: "mouseReleased", ...pontoInerte, button: "left", clickCount: 1 },
    sessionId,
  );
  await runtimeValue(
    client,
    sessionId,
    `new Promise((resolve) => {
      const current = window.__sotaRuntimeQuality?.inp ?? null;
      if (current !== null) { resolve(current); return; }
      const deadline = Date.now() + 1500;
      const timer = setInterval(() => {
        const observed = window.__sotaRuntimeQuality?.inp ?? null;
        if (observed !== null || Date.now() >= deadline) {
          clearInterval(timer);
          resolve(observed);
        }
      }, 60);
    })`,
  );
}

const collectExpression = `(() => {
  const navigation = performance.getEntriesByType('navigation')[0];
  const memory = performance.memory;
  const values = window.__sotaRuntimeQuality ?? {};
  return {
    lcpMs: values.lcp ?? null,
    cls: values.cls ?? null,
    // Event Timing observado sem interacao humana controlada não é INP.
    eventLatencyMs: values.inp ?? null,
    ttfbMs: navigation ? navigation.responseStart : null,
    // Soma de long tasks desta sessão (inclusive Next dev); não é TBT de lab.
    longTaskBlockingMs: values.longTask ?? null,
    maxHeapMb: memory?.usedJSHeapSize ? memory.usedJSHeapSize / (1024 * 1024) : null,
  };
})()`;

async function medirAmostra(client, target, indice) {
  trace(`navegacao-${indice + 1}/${samplesRequested}`);
  const { targetId } = await client.send("Target.createTarget", { url: "about:blank" });
  const { sessionId } = await client.send("Target.attachToTarget", { targetId, flatten: true });
  await client.send("Page.enable", {}, sessionId);
  await client.send("Page.addScriptToEvaluateOnNewDocument", { source: observerSource }, sessionId);

  const loaded = client.waitFor("Page.loadEventFired", sessionId);
  const navegacao = await client.send("Page.navigate", { url: targetUrl }, sessionId);

  // CONFIRMAR O QUE FOI MEDIDO (2026-09-10). Page.navigate nao falha quando o
  // destino esta fora do ar: o Chrome entrega a PROPRIA pagina de erro, e ela e
  // uma pagina como outra qualquer -- sem <main>, sem landmarks, com meta-viewport
  // proprio. MEDIDO: 3 violacoes de axe e LCP de 84 ms vieram da tela de erro.
  // As checagens abaixo sao aditivas e rodam em TODA amostra.
  if (navegacao?.errorText) {
    throw new Error(
      `Navegacao para ${targetUrl} falhou: ${navegacao.errorText}. ` +
        `Sem o frontend no ar o Chrome entrega a propria pagina de erro, e medi-la ` +
        `produz metrica e veredito de a11y de um documento que nao e o app.`
    );
  }
  await loaded;
  await new Promise((resolve) => setTimeout(resolve, 1_000));

  await confirmarDocumento(client, sessionId, target);
  await medirInteracao(client, sessionId);

  trace(`collect-performance-${indice + 1}`);
  const amostra = await runtimeValue(client, sessionId, collectExpression);
  return { amostra, targetId, sessionId };
}

let client;
let targetId;
let result;
let exitCode = 0;
try {
  trace("resolve-cdp-websocket");
  client = new NativeCdp(await browserWebSocketUrl(cdpEndpoint));
  trace("connect-cdp");
  await client.connect();

  const samples = [];
  let sessionId;
  // S9382 (registro-2026-11-14): await em loop e proibido. A cadeia .then
  // preserva a ORDEM estritamente sequencial -- Promise.all colocaria N
  // renderizadores a medir o mesmo servidor ao mesmo tempo e falsearia o TTFB.
  await Array.from({ length: samplesRequested }).reduce(
    (cadeia, _ignorado, indice) =>
      cadeia.then(async () => {
        const medicao = await medirAmostra(client, target, indice);
        samples.push(medicao.amostra);
        targetId = medicao.targetId;
        sessionId = medicao.sessionId;
        if (indice < samplesRequested - 1) {
          await client.send("Target.closeTarget", { targetId: medicao.targetId });
        }
      }),
    Promise.resolve(),
  );

  // O veredito usa a mediana das amostras; `samples` conserva TODOS os valores,
  // inclusive o pico de aquecimento. Nada e descartado, nada e estimado.
  const chaves = ["lcpMs", "cls", "eventLatencyMs", "ttfbMs", "longTaskBlockingMs", "maxHeapMb"];
  const runtime = Object.fromEntries(
    chaves.map((chave) => [chave, median(samples.map((amostra) => amostra[chave]))]),
  );

  trace("run-axe");
  await runtimeValue(client, sessionId, axeSource);
  const axe = await runtimeValue(client, sessionId, `(async () => {
    // FRONTEIRA DA EXTENSAO (2026-09-09). axe.run(document) varre o documento
    // INTEIRO, inclusive o shadow DOM que extensoes de navegador injetam.
    //
    // MEDIDO: o axe reportava aria-hidden-focus, com 2 nodes, nos alvos
    // ["tinamind-app", 'div[data-sentinel="start"]'] e o equivalente "end".
    // \`git grep\` por "tinamind" e por "data-sentinel" em todo o repositorio
    // devolve NADA -- o elemento nao existe no codigo versionado. Ele vem das
    // extensoes do perfil de medicao (SOTA COCKPIT e NANO TAB, declaradas pelo
    // Tier 0 em 2026-09-09), e o Chrome da 9222 tem 8 targets de extensao.
    //
    // POR QUE ISSO IMPORTA ALEM DO WARNING: sem a exclusao, o veredito de a11y
    // do portao depende de quais extensoes estao instaladas, e o MESMO commit
    // aprova numa maquina e reprova noutra. E o principio que o
    // registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil fixou.
    //
    // A LISTA E POR NOME, E DE PROPOSITO. Uma versao anterior desta correcao
    // excluia todo custom element filho direto do body, e o teste a derrubou:
    // ela removia o next-route-announcer, que e do PROPRIO Next.js e anuncia
    // mudanca de rota a leitores de tela -- cobertura de a11y real. Nome
    // explicito nao mascara componente do projeto, e uma extensao nova faz o
    // warning voltar, que e o comportamento correto: exige nova verificacao.
    const EXTERNOS = ["tinamind-app"];
    const presentes = EXTERNOS.filter((tag) => document.querySelector(tag) !== null);
    const contexto = presentes.length > 0
      ? { exclude: presentes.map((tag) => [tag]) }
      : document;
    const report = await axe.run(contexto);
    const summarize = (items) => items.map((item) => ({
      id: item.id,
      impact: item.impact,
      nodes: item.nodes.length,
      help: item.help,
      // O resumo conserva somente seletor e motivo do axe: e suficiente para
      // localizar a causa no fonte sem despejar todo o DOM no artefato do gate.
      targets: item.nodes.slice(0, 50).map((node) => ({
        target: node.target,
        failureSummary: node.failureSummary,
      })),
    }));
    return {
      violations: report.violations.length,
      incomplete: report.incomplete.length,
      violationDetails: summarize(report.violations),
      incompleteDetails: summarize(report.incomplete),
      // Cobertura declarada, nunca silenciosa: quais raizes externas estavam
      // presentes e ficaram fora da varredura. Lista vazia significa que o axe
      // varreu o documento inteiro.
      excludedRoots: presentes,
    };
  })()`);

  trace("serialize-result");
  result = { runtime, axe, samples, sampleCount: samplesRequested };
} catch (error) {
  result = { error: error instanceof Error ? error.message : String(error) };
  exitCode = 1;
} finally {
  if (client && targetId) await client.send("Target.closeTarget", { targetId }).catch(() => {});
  client?.close();
  await new Promise((resolve) => process.stdout.write(`${JSON.stringify(result)}\n`, resolve));
  process.exit(exitCode);
}

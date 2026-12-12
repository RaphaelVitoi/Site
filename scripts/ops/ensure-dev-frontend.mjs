/* eslint-disable no-await-in-loop */
import { spawn } from 'node:child_process';
import { mkdir, open, readFile, unlink } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { setTimeout as delay } from 'node:timers/promises';

export async function isFrontendReady(base) {
  try {
    const response = await fetch(new URL('/api/auth/session', base), { signal: AbortSignal.timeout(2000) });
    return response.ok;
  } catch {
    return false;
  }
}

async function acquireLock(lockPath, deadline, base) {
  while (Date.now() < deadline) {
    if (await isFrontendReady(base)) return 'reused';
    try {
      const lock = await open(lockPath, 'wx');
      await lock.writeFile(String(process.pid));
      return lock;
    } catch (error) {
      if (error.code !== 'EEXIST') throw error;
      await handleExistingLock(lockPath);
      await delay(250);
    }
  }
  return null;
}

async function handleExistingLock(lockPath) {
  const owner = Number(await readFile(lockPath, 'utf8').catch(() => ''));
  if (owner > 0) {
    try {
      process.kill(owner, 0);
    } catch (probeError) {
      if (probeError.code === 'ESRCH') await unlink(lockPath).catch(() => {});
    }
  }
}

async function startFrontend({ root, base, deadline, logs, lock, lockPath }) {
  let child;
  let ready = false;
  try {
    if (await isFrontendReady(base)) return 'reused';
    const outPath = path.join(logs, 'dev-frontend.log');
    const errPath = path.join(logs, 'dev-frontend.err.log');
    let outLog;
    let errLog;
    let spawnError;
    try {
      // Spawn direto do binario do Next via node (sem cmd.exe/npm no meio):
      // medido em 2026-12-07 que qualquer camada cmd no caminho detached do
      // Windows perde os handles de saida -- o sink recebia apenas prompts
      // de Ctrl-C, nenhuma linha do Next, em tres variantes testadas (fd
      // via stdio, redirecao como argumento e launcher .cmd). O spawn
      // direto com fds e o mesmo padrao que o backend (python) ja usa com
      // sucesso. O hook predev do npm (ensure-dev-backend) fica de fora:
      // os chamadores do lifecycle sobem o backend antes do frontend.
      outLog = await open(outPath, 'a');
      errLog = await open(errPath, 'a');
      const port = new URL(base).port || '3000';
      const nextBin = path.join(root, 'node_modules', 'next', 'dist', 'bin', 'next');
      child = spawn(process.execPath, [nextBin, 'dev', '-p', port], {
        cwd: path.join(root, 'frontend'),
        detached: true,
        windowsHide: true,
        stdio: ['ignore', outLog.fd, errLog.fd],
        env: { ...process.env },
      });
      child.on('error', (error) => {
        spawnError = error;
      });
      child.unref();
    } finally {
      await outLog?.close();
      await errLog?.close();
    }
    while (Date.now() < deadline) {
      if (spawnError) throw spawnError;
      if (child.exitCode !== null) {
        throw new Error(`Frontend encerrou (${child.exitCode}); consulte ${path.join(logs, 'dev-frontend.err.log')}.`);
      }
      if (await isFrontendReady(base)) {
        ready = true;
        return 'started';
      }
      await delay(500);
    }
    throw new Error(`Frontend nao respondeu dentro do prazo; consulte ${path.join(logs, 'dev-frontend.err.log')}.`);
  } finally {
    if (child && !ready) child.kill();
    await lock.close();
    await unlink(lockPath).catch(() => {});
  }
}

export async function ensureFrontend({
  root,
  base = 'http://localhost:3000',
  timeoutMs = 60000,
  logsDir = process.env.SITE_DEV_LOGS_DIR,
}) {
  if (await isFrontendReady(base)) return 'reused';
  const url = new URL(base);
  if (url.protocol !== 'http:' || !['127.0.0.1', 'localhost', '[::1]'].includes(url.hostname)) {
    throw new Error('Frontend configurado indisponivel; inicializacao automatica limitada ao loopback HTTP.');
  }
  const sharedLockDir = path.join(root, '..', 'site-dev-logs');
  await mkdir(sharedLockDir, { recursive: true });
  const lockPath = path.join(sharedLockDir, `dev-frontend-${url.port || '3000'}.lock`);
  const logs = logsDir ? path.resolve(logsDir) : sharedLockDir;
  await mkdir(logs, { recursive: true });
  const deadline = Date.now() + timeoutMs;
  const lock = await acquireLock(lockPath, deadline, base);
  if (lock === 'reused') return 'reused';
  if (!lock) throw new Error('Outra inicializacao do frontend nao concluiu dentro do prazo.');
  const result = await startFrontend({ root, base, deadline, logs, lock, lockPath });
  return result;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
  const base = process.env.NEXT_PUBLIC_APP_URL || 'http://localhost:3000';
  try {
    const result = await ensureFrontend({ root, base });
    console.log(`[dev] Frontend ${result}: ${base}`);
  } catch (error) {
    console.error(`[dev] ${error.message}`);
    process.exitCode = 1;
  }
}

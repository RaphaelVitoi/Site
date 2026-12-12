/**
 * IDENTITY: JSON-LD SEO Generator
 * PATH: src/components/seo/JsonLd.tsx
 * ROLE: Injetar metadados estruturados para o Google (Schema.org) com tipagem estrita.
 *
 * O6: sem nonce deliberadamente — ler `headers()` aqui dinamizaria todas as
 * rotas estáticas; o bloco `application/ld+json` não é executável pelo
 * navegador, então a ausência de nonce não executa nada (só pode gerar um
 * aviso de console). Os scripts do Next recebem nonce pelo proxy.
 */

export default function JsonLd({ data }: Readonly<{ data: Record<string, unknown> | Record<string, unknown>[] }>) {
  return <script type="application/ld+json">{JSON.stringify(data)}</script>;
}

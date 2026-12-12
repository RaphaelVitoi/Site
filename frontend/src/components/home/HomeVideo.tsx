'use client';

import { useEffect, useRef, useState } from 'react';

/**
 * Vídeo da home (M11): sem autoplay no caminho crítico. O play só dispara
 * quando o player entra na viewport, uma única vez por entrada, e nunca
 * sob `prefers-reduced-motion` ou Save-Data — nesses casos fica o primeiro
 * quadro parado (preload metadata). O clique do usuário também pode
 * disparar pelo onPlay nativo do elemento.
 */
export function HomeVideo() {
  const [videoReady, setVideoReady] = useState(false);
  const videoRef = useRef<HTMLVideoElement>(null);

  useEffect(() => {
    const v = videoRef.current;
    if (!v) return;
    v.muted = true;
    const reduced =
      typeof window.matchMedia === 'function' && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const saveData = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection?.saveData === true;
    if (reduced || saveData) {
      setVideoReady(true);
      return;
    }
    let observer: IntersectionObserver | null = null;
    const playOnce = () => {
      void Promise.resolve(v.play())
        .then(() => setVideoReady(true))
        .catch(() => setVideoReady(true));
    };
    if ('IntersectionObserver' in window) {
      observer = new IntersectionObserver(
        (entries) => {
          if (entries[0]?.isIntersecting) playOnce();
        },
        { threshold: 0.35 },
      );
      observer.observe(v);
    } else {
      playOnce();
    }
    return () => observer?.disconnect();
  }, []);

  return (
    <div className="border-light-border bg-light-surface rounded-md border p-3 shadow-[0_8px_32px_rgba(13,12,10,0.04)]">
      <div className="bg-light-text-main relative overflow-hidden rounded border border-[var(--color-light-text-accent)]">
        {/* Overlay label */}
        <div className="bg-light-text-main pointer-events-none absolute top-0 right-0 left-0 z-10 flex items-center justify-between px-6 py-3.5 font-mono text-xs tracking-[0.14em] text-white uppercase">
          <span>raphaelvitoi.mp4</span>
          <span>Poker Racional · SOTA</span>
        </div>
        <video
          ref={videoRef}
          src="/raphaelvitoi.mp4"
          preload="metadata"
          muted
          loop
          playsInline
          aria-describedby="video-raphaelvitoi-description"
          className={`block aspect-video w-full object-cover transition-opacity duration-[1.2s] ${videoReady ? 'opacity-100' : 'opacity-0'}`}
          onCanPlay={() => setVideoReady(true)}
        >
          <track kind="captions" src="/captions/raphaelvitoi.pt-BR.vtt" srcLang="pt-BR" label="Português" default />
          Seu navegador não suporta a tag de vídeo.
        </video>
        <p id="video-raphaelvitoi-description" className="sr-only">
          Vídeo visual de apresentação do Poker Racional. O áudio permanece desativado nesta página; o conteúdo técnico
          está disponível em texto nas seções adjacentes.
        </p>
      </div>
    </div>
  );
}

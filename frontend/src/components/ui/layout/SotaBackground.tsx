'use client';

import { useSurface } from '@/components/ui/layout/SurfaceContext';
import { useEffect, useRef } from 'react';

export default function SotaBackground() {
  const light = useSurface() === 'editorial';

  // SOTA: Substituição de useState por useRef para bypassar o React Fiber
  // Atualizar estado no 'mousemove' causava re-renderizações 60x por segundo, afogando a CPU.
  const orb1Ref = useRef<HTMLDivElement>(null);
  const orb2Ref = useRef<HTMLDivElement>(null);
  const orb3Ref = useRef<HTMLDivElement>(null);
  const rafRef = useRef<number | null>(null);

  useEffect(() => {
    if (light) return;
    if (
      typeof globalThis.matchMedia === 'function' &&
      globalThis.matchMedia('(prefers-reduced-motion: reduce)').matches
    ) {
      return;
    }

    const handleMouseMove = (e: MouseEvent) => {
      if (rafRef.current) cancelAnimationFrame(rafRef.current);

      rafRef.current = requestAnimationFrame(() => {
        const x = (e.clientX / globalThis.innerWidth) * 2 - 1;
        const y = (e.clientY / globalThis.innerHeight) * 2 - 1;

        if (orb1Ref.current) orb1Ref.current.style.transform = `translate(${x * -20}px, ${y * -20}px)`;
        if (orb2Ref.current) orb2Ref.current.style.transform = `translate(${x * 30}px, ${y * 30}px)`;
        if (orb3Ref.current) orb3Ref.current.style.transform = `translate(${x * -15}px, ${y * -15}px)`;
      });
    };

    // Passagem da flag passive para não bloquear a thread de scroll do navegador
    globalThis.addEventListener('mousemove', handleMouseMove, {
      passive: true,
    });
    return () => {
      globalThis.removeEventListener('mousemove', handleMouseMove);
      if (rafRef.current) cancelAnimationFrame(rafRef.current);
    };
  }, [light]);

  if (light) {
    return (
      <div className="pointer-events-none fixed inset-0 z-[-1] overflow-hidden bg-[#F5F4F0] transition-colors duration-500">
        {/* SOTA: Textura de Grain Ethereal em Fundo Claro */}
        <div className="bg-grain pointer-events-none absolute inset-0 z-20 opacity-[0.03] mix-blend-multiply" />
      </div>
    );
  }

  return (
    <div className="bg-bg-base pointer-events-none fixed inset-0 z-[-1] overflow-hidden transition-colors duration-500">
      {/* SOTA: Textura de Grain Nativa (Via CSS Utility) */}
      <div className="bg-grain pointer-events-none absolute inset-0 z-20 opacity-[0.03] mix-blend-overlay" />

      {/* Grid com Fade */}
      <div className="absolute inset-0 z-0 bg-[linear-gradient(rgba(255,255,255,0.02)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.02)_1px,transparent_1px)] mask-[radial-gradient(ellipse_100%_100%_at_50%_0%,#000_40%,transparent_100%)] bg-size-[60px_60px]" />

      {/* Orbs interativos (SOTA High-End Colors) */}
      <div
        ref={orb1Ref}
        className="bg-accent-indigo/20 absolute top-[-10%] left-[-10%] h-[60%] w-[60%] rounded-full mix-blend-screen blur-[180px] transition-transform duration-1500 ease-out"
      />
      <div
        ref={orb2Ref}
        className="bg-accent-emerald/15 absolute right-[-10%] bottom-[-15%] h-[70%] w-[70%] rounded-full mix-blend-screen blur-[180px] transition-transform delay-75 duration-1500 ease-out"
      />
      <div
        ref={orb3Ref}
        className="bg-accent-rose/10 absolute top-[30%] left-[50%] h-[40%] w-[40%] rounded-full mix-blend-screen blur-[150px] transition-transform delay-150 duration-2000 ease-out"
      />

      {/* Vinheta SOTA Gold (Profundidade Máxima) */}
      <div className="absolute inset-0 z-10 bg-[radial-gradient(circle_at_center,transparent_20%,#020617_100%)] opacity-90" />
    </div>
  );
}

import { NextResponse } from 'next/server';
import { encaminharPostJsonDeOperador } from '@/lib/server/operator-gateway';

export const runtime = 'nodejs';
export const dynamic = 'force-dynamic';

export async function POST(request: Request) {
  let payload: unknown;
  try {
    payload = await request.json();
  } catch {
    return NextResponse.json({ status: 'ERROR', error: 'Corpo JSON inválido.' }, { status: 400 });
  }
  return encaminharPostJsonDeOperador('/api/files/delete', payload);
}

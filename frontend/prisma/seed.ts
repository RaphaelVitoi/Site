/* eslint-disable no-console */
import { PrismaClient } from '@prisma/client';
import { PrismaLibSql } from '@prisma/adapter-libsql';
import path from 'node:path';
import { seedContent } from './seed-content';
import { seedScenarios } from './seed-scenarios';

function getDatabaseUrl(): string {
    const rawUrl = process.env['DATABASE_URL'];
    if (rawUrl && rawUrl !== 'undefined' && rawUrl !== 'null' && rawUrl.trim() !== '') {
        return rawUrl;
    }
    const dbPath = path.resolve(process.cwd(), 'prisma/dev.db').replaceAll('\\', '/');
    return `file:${dbPath}`;
}

const adapter = new PrismaLibSql({ url: getDatabaseUrl() });
const prisma = new PrismaClient({ adapter });

async function main() {
      console.log( '=== [SISTEMA] INICIANDO INJEÇÃO SOTA (Fase 3) ===' );

    await seedScenarios( prisma );
    await seedContent( prisma );

      console.log( '=== [VITORIA] BANCO DE DADOS SOTA POPULADO ===' );
}

main()
    .catch( ( e ) => {
        console.error( '[ENTROPIA CRITICA] Erro durante o Seed:', e );
        process.exit( 1 );
    } )
    .finally( async () => {
        await prisma.$disconnect();
    } );


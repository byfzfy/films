// The provider never changes by itself (director, 2026-12-28)
import test from 'node:test';
import assert from 'node:assert/strict';
import {productionWriter} from '../lib/antigravity.mjs';
import {providerOf,defaultEngine} from '../lib/engines.mjs';
const job="StudioCraft production task for film pushed. STEP: the story.";
test('an unavailable writer stops with a clear message and nobody else is asked',async()=>{
 for(const id of ['claude-opus-5-5-medium','gemini-4-neon-medium']){const calls=[];
  await assert.rejects(productionWriter(id,job,async x=>{calls.push(x);throw Object.assign(Error('quota'),{retryWriter:true})}),/Nothing was switched/);
  assert.deepEqual(calls,[id]);}
});
test('a good answer is passed on',async()=>{assert.equal(await productionWriter('gemini-4-neon-medium',job,async()=>'ok'),'ok')});
test('providers have honest names',()=>{
 assert.equal(defaultEngine,'code:desktop');assert.equal(providerOf('code:desktop'),'Claude (desktop app)');assert.equal(providerOf('code:claude-opus-5-6'),'Claude (command line)');
 assert.equal(providerOf('claude-opus-5-5-high'),'Claude through Antigravity');assert.equal(providerOf('gemini-4-neon-high'),'Gemini through Antigravity');
});

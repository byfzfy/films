# Known issues
- The card has 8 GB (RTX 5060, 8,151 MiB), not 12.
- The 35B model needs nearly all free memory (about 18 GB). It must not run beside Blender or the test suite. The card lock takes care of renders; tests are on the person who starts them.
- With under 3.5 GB of free memory the studio starts only one agent at a time. The tests crew and two then fail for that reason alone.
- test/limit.mjs: 2 of 41 fail, "no smaller model is named anywhere" and "no other place chooses a model". lib/engines.mjs and lib/antigravity.mjs hold the list the person picks from and named smaller models before this mission; lib/providers.mjs names an Opus model. The test was not loosened.
- The local vision model cannot judge quality (7 of 12 right). No local score for beauty, acting, voice or music.
- The local scene review does not reach every scene of a long film in one round; the missed ones are listed.
- studio/local/senses/tests/run.py takes 2.5 to 3 minutes.
- Pages that need the person's sign-in (YouTube Studio Research, vidIQ, TubeBuddy) need an outside AI with a browser.
- Claude Pro works only while a session of the desktop app is open in this folder. Otherwise the next provider takes over after about 6 minutes.

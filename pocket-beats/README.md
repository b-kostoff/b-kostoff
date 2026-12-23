# Pocket beats

A simple phone-friendly music maker: a step sequencer with drums, bass, keys, guitar and voice.

- Tap squares to add hits and notes, press play to loop. Metronome and tap tempo sit next to the key.
- Patterns A to H, each 4 or 8 beats long. Copy to new duplicates the current pattern into an empty slot for variations.
- Song mode chains patterns in any order (up to 32 blocks) and the screen follows along while it plays.
- Every instrument has its own drive, phaser, echo and volume.
- Drum kits: Standard, 808, 909, Rock, Jazz (brushes and ride). Rows: kick, snare, clap, hat, open hat, low and high tom, cowbell. Tap "More percussion" for crash, rim, conga and tambourine (they show by themselves when a pattern uses them). The Standard, 808 and 909 kits use drum-machine versions of the cowbell, crash, rim and conga; the Rock and Jazz kits use acoustic ones.
- Bass: synth, 808, upright (jazz), electric fingers, electric pick.
- Keys: soft synth, electric piano, organ, G-funk lead, music box bell, synth brass, acid, grand piano, clav, strings.
- Guitar: power chords, full chords or single notes; open or palm-muted; amps Crunch, High gain, Scooped groove metal (Dimebag-style), Clean jazz and Acoustic.
- Voice: choir ooh, choir aah, a talkbox that sings "wah", "yeah" and "wee", and a hip-hop hype man shouting "hey!", "yeah!", "ho!", "uh!" and "what!" (one word per row).
- My voice: record your own voice on the Voice tab (up to 6 seconds; a thin line under Record shows the time left). You can keep up to 8 recordings, V1 to V8. "My voice: melody" plays a recording at a different note on each row (a sung note is tuned to your key); the V picker next to Record chooses which recording, and each pattern remembers its own, so pattern A can sing "hey" and pattern B "what". "My voice: chops V1–V8" plays each recording as recorded, one per row. Presets keep your voice selected.
- My songs: tap Save & share, name the song and tap Save. Songs are saved on your phone together with your voice recordings. Send turns a saved song into a small file you can text to a friend; they tap Save & share, then Open a song file, and get your voice too (share links can't carry audio).
- Download audio: in Save & share, Download WAV saves the song as a stereo WAV file (44.1 kHz, 16-bit), ready for YouTube, SoundCloud or a Spotify distributor. With Song mode on you get the whole song; otherwise the current pattern 4 times. Muted tracks are left out.
- Everything stays in the key you pick (any major or minor key), so anything you tap fits.
- Presets by genre: hip-hop, electronic, rock and metal, acoustic and jazz, soul, funk and reggae.
- Share: the Share button makes a link that holds the whole song; paste a friend's link or code to load theirs.

Everything is in `index.html`, with sounds synthesized by the Web Audio API. Open it in a browser; no server needed.
On iPhone, turn off silent mode to hear it.

# Audio Assets

This directory should contain audio files for the auditory tests.

## Required Audio Files

For production use, add the following audio files:

### Tone Pair Test
- `tone_1000hz.mp3` - 1000 Hz pure tone
- `tone_800hz.mp3` - 800 Hz pure tone
- `tone_1200hz.mp3` - 1200 Hz pure tone
- Additional tones as needed

### Oddball Test
- Sequence audio files for oddball detection

### Melody Memory Test
- Musical note files at various frequencies

## Generating Audio Files

You can generate pure tone audio files using:

1. **Audacity** (Free, Open Source)
   - Generate > Tone
   - Set frequency, duration, and amplitude
   - Export as MP3 or WAV

2. **Python (scipy)**
   ```python
   import numpy as np
   from scipy.io import wavfile
   
   def generate_tone(frequency, duration, sample_rate=44100):
       t = np.linspace(0, duration, int(sample_rate * duration))
       tone = np.sin(2 * np.pi * frequency * t)
       return (tone * 32767).astype(np.int16)
   
   # Generate 1000 Hz tone for 1 second
   tone = generate_tone(1000, 1.0)
   wavfile.write('tone_1000hz.wav', 44100, tone)
   ```

3. **Online Tone Generators**
   - https://www.szynalski.com/tone-generator/
   - https://onlinetonegenerator.com/

## Note

The current implementation simulates audio playback. For production, integrate actual audio files using the `audioplayers` package.

# pip install midiutil
from midiutil import MIDIFile

# --- MIDI setup ---
bpm = 155
track = 0
channel = 0
time = 0          # start time in beats
duration = 1      # each note = 1 beat
volume = 100

# Create a new MIDI file with 1 track
midi = MIDIFile(1)
midi.addTempo(track, time, bpm)

# --- Bassline in G minor (16 beats long) ---
# G2 = 43; G minor scale notes roughly around G2-G3
bassline_notes = [43, 46, 48, 50, 51, 55, 53, 50, 43, 46, 48, 50, 51, 55, 53, 50]

# Add notes to track
for i, note in enumerate(bassline_notes):
    midi.addNote(track, channel, note, time + i * duration, duration, volume)

# --- Save file ---
with open("bassline_g_155bpm_16beats.mid", "wb") as output_file:
    midi.writeFile(output_file)

print("✅ MIDI file created: bassline_g_155bpm_16beats.mid")

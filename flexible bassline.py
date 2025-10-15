# pip install midiutil
from midiutil import MIDIFile

# --- USER CONFIGURABLE VARIABLES ---
bpm = 155                 # tempo in beats per minute
root_note = 43            # MIDI note number for G2
scale_intervals = [3, 5, 7, 8, 10]  # G minor scale (semitones above root)
note_range = 12           # +/- range (in semitones) around root
note_duration = 0.5       # duration of each note in beats (0.25 = 16th, 1 = quarter)
num_beats = 16            # total beats in the bassline
volume = 100              # note velocity (0–127)

# --- MIDI SETUP ---
track = 0
channel = 0
time = 0  # start time
midi = MIDIFile(1)
midi.addTempo(track, time, bpm)

# --- BASSLINE GENERATION ---
# We'll move through scale degrees and randomize slightly within the range
import random

notes = []
for i in range(int(num_beats / note_duration)):
    base = root_note + random.choice(scale_intervals)
    variation = random.randint(-note_range // 2, note_range // 2)
    notes.append(base + variation)

# --- ADD NOTES TO TRACK ---
for i, note in enumerate(notes):
    midi.addNote(track, channel, note, time + i * note_duration, note_duration, volume)

# --- SAVE FILE ---
output_filename = "flexible_bassline.mid"
with open(output_filename, "wb") as output_file:
    midi.writeFile(output_file)

print(f"✅ Created {output_filename}")
print(f"- BPM: {bpm}")
print(f"- Note Duration: {note_duration} beats")
print(f"- Note Range: ±{note_range // 2} semitones around root ({root_note})")
print(f"- Total notes: {len(notes)}")

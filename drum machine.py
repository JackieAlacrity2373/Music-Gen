# pip install midiutil
from midiutil import MIDIFile

# --- USER CONFIGURABLE VARIABLES ---
bpm = 120
num_steps = 16          # total steps (e.g., 16 = one bar of 1/16 notes)
step_duration = 0.25    # each step = 1/16 note (0.25 beats)
volume = 100

# MIDI note numbers (General MIDI drum map)
drums = {
    "kick": 36,   # Bass Drum 1
    "snare": 38,  # Acoustic Snare
    "hihat": 42,  # Closed Hi-hat
    "clap": 39,   # Hand Clap
}

# --- DRUM PATTERNS (1 = hit, 0 = rest) ---
# You can edit these patterns freely before running
patterns = {
    "kick":  [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0],
    "snare": [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    "hihat": [1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
    "clap":  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
}

# --- MIDI SETUP ---
track = 0
channel = 9  # channel 10 in MIDI = drums (0-indexed)
time = 0
midi = MIDIFile(1)
midi.addTempo(track, time, bpm)

# --- SEQUENCER LOOP ---
for drum_name, note in drums.items():
    pattern = patterns.get(drum_name, [])
    for i, step in enumerate(pattern):
        if step == 1:
            midi.addNote(track, channel, note, i * step_duration, step_duration, volume)

# --- SAVE FILE ---
output_filename = "drum_step_sequence.mid"
with open(output_filename, "wb") as output_file:
    midi.writeFile(output_file)

print(f"✅ Created {output_filename}")
print(f"BPM: {bpm} | Steps: {num_steps} | Duration per step: {step_duration} beats")
print("Edit the 'patterns' dictionary to create new rhythms!")

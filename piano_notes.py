#!/usr/bin/env python3
"""piano_notes - Musical note frequencies."""
import sys, argparse, json, math

NOTES = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]

def note_freq(note, octave):
    idx = NOTES.index(note.upper())
    semitones = (octave - 4) * 12 + (idx - 9)
    return 440.0 * (2 ** (semitones / 12))

def freq_to_note(freq):
    semitones = 12 * math.log2(freq / 440.0)
    midi = round(semitones) + 69
    note = NOTES[midi % 12]
    octave = (midi // 12) - 1
    cents = round((semitones - round(semitones)) * 100)
    return note, octave, cents

def main():
    p = argparse.ArgumentParser(description="Musical notes")
    sub = p.add_subparsers(dest="cmd")
    f = sub.add_parser("freq"); f.add_argument("note"); f.add_argument("octave", type=int, nargs="?", default=4)
    n = sub.add_parser("note"); n.add_argument("frequency", type=float)
    s = sub.add_parser("scale"); s.add_argument("root", default="C"); s.add_argument("--type", choices=["major","minor","chromatic"], default="major")
    args = p.parse_args()
    if args.cmd == "freq":
        f = note_freq(args.note, args.octave)
        print(json.dumps({"note": args.note, "octave": args.octave, "frequency": round(f, 2), "wavelength_cm": round(34300/f, 2)}))
    elif args.cmd == "note":
        n, o, c = freq_to_note(args.frequency)
        print(json.dumps({"frequency": args.frequency, "note": n, "octave": o, "cents_off": c}))
    elif args.cmd == "scale":
        intervals = {"major": [0,2,4,5,7,9,11], "minor": [0,2,3,5,7,8,10], "chromatic": list(range(12))}
        root_idx = NOTES.index(args.root.upper())
        scale = [{"note": NOTES[(root_idx+i)%12], "frequency": round(note_freq(NOTES[(root_idx+i)%12], 4), 2)} for i in intervals[args.type]]
        print(json.dumps({"root": args.root, "type": args.type, "notes": scale}, indent=2))
    else: p.print_help()

if __name__ == "__main__": main()

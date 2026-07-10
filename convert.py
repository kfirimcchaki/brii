import json

def convert_chart(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as f:
        a = json.load(f)

    # Extract top level variables with defaults
    player1 = a.get('player1', 'bf')
    player2 = a.get('player2', 'dad')
    gfVersion = a.get('gfVersion', 'gf')
    song_name = a.get('song', 'Test')
    needsVoices = a.get('needsVoices', True)
    stage = a.get('stage', 'stage')
    validScore = a.get('validScore', True)
    bpm = a.get('bpm', 150)
    speed = a.get('speed', 1.0)
    
    # Defaults for legacy format keys missing in new format
    gameOverChar = 'bf-dead'
    gameOverSound = 'fnf_loss_sfx'
    splashSkin = 'noteSplashes'
    arrowSkin = ''

    # Process notes
    notes = []
    for sec in a.get('notes', []):
        sec_beats = sec.get('sectionBeats', 4)
        alt_anim = sec.get('altAnim', False)
        must_hit = sec.get('mustHitSection', True)
        
        # If lengthInSteps is missing, calculate from sectionBeats
        length_in_steps = sec.get('lengthInSteps')
        if length_in_steps is None:
            length_in_steps = int(sec_beats * 4)
            
        type_of_section = 0
        section_notes = sec.get('sectionNotes', [])
        gf_section = sec.get('gfSection', False)
        sec_bpm = sec.get('bpm', bpm)
        change_bpm = sec.get('changeBPM', False)

        notes.append({
            "sectionBeats": sec_beats,
            "altAnim": alt_anim,
            "mustHitSection": must_hit,
            "lengthInSteps": length_in_steps,
            "typeOfSection": type_of_section,
            "sectionNotes": section_notes,
            "gfSection": gf_section,
            "bpm": sec_bpm,
            "changeBPM": change_bpm
        })

    # Process events
    events = []
    for ev in a.get('events', []):
        if len(ev) == 2:
            time_val, sub_evs = ev
            new_sub_evs = []
            for sub in sub_evs:
                # Pad/truncate sub-event to exactly length 6
                sub_list = list(sub)
                if len(sub_list) < 6:
                    sub_list += [""] * (6 - len(sub_list))
                else:
                    sub_list = sub_list[:6]
                new_sub_evs.append(sub_list)
            events.append([time_val, new_sub_evs])
        else:
            # Fallback if event format is different
            events.append(ev)

    # Build the 'song' dict in exact same order as B.json
    song_dict = {
        "gameOverChar": gameOverChar,
        "gameOverSound": gameOverSound,
        "player1": player1,
        "gfVersion": gfVersion,
        "notes": notes,
        "events": events,
        "player2": player2,
        "splashSkin": splashSkin,
        "song": song_name,
        "needsVoices": needsVoices,
        "arrowSkin": arrowSkin,
        "stage": stage,
        "validScore": validScore,
        "bpm": bpm,
        "speed": speed
    }

    # Wrap inside top-level 'song'
    output_data = {
        "song": song_dict
    }

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent='\t', ensure_ascii=False)

if __name__ == '__main__':
    convert_chart('a.json', 'a_converted.json')
    print("Conversion complete!")

import sounddevice as sd
import wavio as wv
import os
import time
try :
    rec_num = int(input("How many recordings? "))
    duration  = float(input("Duration per recording (seconds): "))
except ValueError :
    print("Please enter a valid input.")
    exit()

freq  = 48000

def record_save(index : int) -> str:
    print(f"recording {index+1} ..... of {duration} seconds. ")
    total_samples = int(duration * freq)

    recording = sd.rec(total_samples , samplerate= freq, channels = 2)
    sd.wait()


    base_name = f"recording_{index}"
    path_wavio = f"{base_name}_wavio.wav"

    wv.write(path_wavio, recording, freq , sampwidth =2)
    print(f" Saved : {path_wavio} ({os.path.getsize(path_wavio)/1024 : .1f} KB)")

    return path_wavio

if __name__ == "__main__":
    print(f" Ready to create {rec_num} files of {duration}s each......speak in : ")

    for i in range(3,0,-1):
        print(f"   ⏳ {i}…")
        sd.sleep(1000)
    print("   🎙️  START!")

    saved_files = []

    for i in range(rec_num):
        try:
            path = record_save(i)
            saved_files.append(path)
        except Exception as e:
            print(f"  error on recording {i+1} ; {e}")
            break
    if saved_files and input("Want to play all these recordings(Y/N)?\n").strip().lower() == "y":
        print("\n Playing back all recordings.")
        for f in saved_files:
            wav = wv.read(f)
            print(f"playing {f}")
            sd.play(wav.data, wav.rate)
            sd.wait()
            sd.sleep(1000)
        print("Playback Complete.")
    else:
        print("All recordings saved !")
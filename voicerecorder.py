"""Create a Voice Recorder using Python
Last Updated :
2 Apr, 2025
Python can be used to perform a variety of tasks. One of them is creating a voice recorder. We can use python's sounddevice module to record and play audio. This module along with the wavio or the scipy module provides a way to save recorded audio.


Installation:
sounddevice: This module provides functions to play and record NumPy arrays containing audio signals. Let's install it by running the following command:

pip install sounddevice.

We can use either wavio and scipy to save the recorded audio in file format. We will see both of them here.

To install wavio:

pip install wavio

To install scipy:

pip install scipy"""

import sounddevice as sd
import wavio as wv

freq = 44100

duration = 5

recording  = sd.rec(int(duration * freq) , samplerate = freq, channels = 2)
sd.wait()
wv.write("recording1.wav", recording , freq, sampwidth = 2)

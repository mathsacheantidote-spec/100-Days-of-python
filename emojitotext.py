"""Convert emoji into text in Python
Last Updated :
9 Jan, 2026
Emojis are widely used in modern digital communication, but sometimes you may want to convert them into text for data processing, sentiment analysis, or cleaning text data. In Python, this can be easily done using the demoji module"""

import demoji
#  demoji.download_codes() It is an unused attribute as emoji codes are now distributed directly with the demoji package.

text =  "Happy Diwali🪔🪔 bhai"
a1 = demoji.replace(text , "")
print(a1)
text = "Happy Diwali🪔🪔 bhai"
a2 = demoji.replace_with_desc(text)
print(a2)
text = "Good morning ☀️😊"
a3 = demoji.findall(text)
print(a3)

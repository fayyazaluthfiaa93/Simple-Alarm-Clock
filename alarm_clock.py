import time
import winsound

penanda = False;
filename ="music.wav"

while True:
    user_input=input("Bunyikan Alarm pada pukul : ")
    
    while True:
        jam = time.strftime("%H:%M")
        if user_input == jam:
           winsound.PlaySound(filename, winsound.SND_FILENAME)
           jawab = input("bangun / tidak ? ")
           if jawab == "tidak":
                time.sleep(1)
           else:
              jawab == "bangun"
              penanda = True
              break
        else:
            time.sleep(1)
    if penanda == True:
        break

        
                
                

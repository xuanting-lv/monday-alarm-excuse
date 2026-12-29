"""Monday Ate My Alarm — make.fun entry."""
import os
LINE="Sorry I'm late — Monday ate my 7 a.m. alarm, so my cat promoted herself to management and woke me at 9:12 by sitting on my face and filing a formal complaint in meows."
def main():
    try:
        os.makedirs("/output",exist_ok=True); p="/output/entry.txt"
    except OSError:
        p="entry.txt"
    open(p,"w",encoding="utf-8").write(LINE)
    print(LINE)
if __name__=="__main__": main()

import sys
SKILLS=[("code-review","review a diff for bugs and style"),("debug","systematic debugging loop"),("docs","write and maintain docs"),("release","cut a release safely")]
def main():
    a=sys.argv[1:]
    if a and a[0]=="list" or not a:
        for n,d in SKILLS: print(f"{n:<14} {d}")
if __name__=="__main__": main()

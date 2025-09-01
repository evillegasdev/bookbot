
def get_num_words(file):
    return len(file.split())

def character_count(file):
    chdict = {}
    for ch in sorted(set(file.lower())):
        chdict[ch] = file.lower().count(ch)
    return chdict

def book_report(file, filepath):
    chdict = character_count(file)
    dictlist = [{"ch":x, "num":chdict[x]} for x in chdict if x.isalpha()]
    dictlist.sort(reverse= True, key= lambda x: x["num"])
    dictliststr = ""
    for i in dictlist:
        dictliststr += f"\n{i['ch']}: {i['num']}" 
    bookrep = "=" * 12 + " BOOKBOT " + "=" * 12 + "\n" \
              + f"Analyzing book found at {filepath}...\n" \
              + "-" * 11 + " Word Count " + "-" * 10 + "\n" \
              + f"Found {get_num_words(file)} total words\n" \
              + "-" * 9 + " Character Count " + "-" * 7 \
              + dictliststr + "\n" \
              + "=" * 13 + " END " + "=" * 15
    return bookrep
              
    

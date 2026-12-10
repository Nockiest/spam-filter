import os
import utils
class Corpus():
    def __init__(self, filepath):
        self.filepath = filepath
    
    def emails(self):
        # Go through all emails and print the filename and the message body
        # ignore files beginning with !
        for fname in os.listdir(self.filepath):
            if fname.startswith("!"):
                continue
            with open(os.path.join(self.filepath, fname), "r", encoding="utf-8") as f:
                contents = f.read()
            yield fname, contents
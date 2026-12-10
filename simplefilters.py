import os
from corpus import Corpus
from basefilter import BaseFilter
class NaiveFilter(BaseFilter):
    def test(self, output_dir: str):
        corpus = Corpus(output_dir)
        prediction_path = os.path.join(output_dir, "!prediction.txt")
        file = open(prediction_path, "w")
        
        for  fname, contents in corpus.emails():
            file.write(f"{fname} {self.neg_tag}\n")
        
        file.close()

class ParanoidFilter(BaseFilter):
    pass

class RandomFilter(BaseFilter):
    pass

SPAM_TAG = "SPAM"
HAM_TAG = "HAM"
if __name__ == "__main__":
    output_dir = "spam-data-12-s75-h25/1"
    filter =NaiveFilter(SPAM_TAG, HAM_TAG)
    filter.test(output_dir)
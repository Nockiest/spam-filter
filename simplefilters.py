import os
from corpus import Corpus
from basefilter import BaseFilter
import random


class NaiveFilter(BaseFilter):
    def test(self, output_dir: str):
        corpus = Corpus(output_dir)
        prediction_path = os.path.join(output_dir, "!prediction.txt")
        file = open(prediction_path, "w")
        
        for  fname, contents in corpus.emails():
            file.write(f"{fname} {self.neg_tag}\n")
        
        file.close()

class ParanoidFilter(BaseFilter):
    def test(self, output_dir: str):
        corpus = Corpus(output_dir)
        prediction_path = os.path.join(output_dir, "!prediction.txt")
        file = open(prediction_path, "w")
        
        for  fname, contents in corpus.emails():
            file.write(f"{fname} {self.pos_tag}\n")
        
        file.close()

class RandomFilter(BaseFilter):
     def test(self, output_dir: str):
            corpus = Corpus(output_dir)
            prediction_path = os.path.join(output_dir, "!prediction.txt")
            file = open(prediction_path, "w")
            
            for  fname, contents in corpus.emails():
                chosen_tag = self.pos_tag if random.random() > 0.5 else self.neg_tag
                file.write(f"{fname} {chosen_tag}\n")
            
            file.close()
    

SPAM_TAG = "SPAM"
HAM_TAG = "OK"  # must match the tag used in !truth.txt
if __name__ == "__main__":
    from quality import compute_quality_for_corpus

    for corpus_dir in ["spam-data-12-s75-h25/1", "spam-data-12-s75-h25/2"]:
        for filter_cls in [NaiveFilter, ParanoidFilter, RandomFilter]:
            filter = filter_cls(SPAM_TAG, HAM_TAG)
            filter.test(corpus_dir)
            q = compute_quality_for_corpus(corpus_dir)
            print(f"{corpus_dir}  {filter_cls.__name__:15} quality = {q:.3f}")
            #
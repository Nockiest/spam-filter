import os
from utils import *
from confmat import *

SPAM_TAG = "SPAM"
HAM_TAG = "OK"


def compute_quality_for_corpus(corpus_dir):
    confmat = BinaryConfusionMatrix(pos_tag=SPAM_TAG, neg_tag=HAM_TAG)
    truth_dict = read_classification_from_file(os.path.join(corpus_dir, "!truth.txt"))
    pred_dict = read_classification_from_file(os.path.join(corpus_dir, "!prediction.txt"))
    confmat.compute_from_dicts(truth_dict, pred_dict)
    values = confmat.as_dict()
    tp=values["tp"]
    fp=values["fp"]
    tn=values["tn"]
    fn=values["fn"]
    return quality_score(tp, tn, fp, fn)

def quality_score(tp, tn, fp, fn):
    return (tp+tn)/(tp+10*fp+tn+fn)

if __name__ == "__main__":
    import os
    base_dir = os.path.dirname(os.path.abspath(__file__))
    corpus_dir = os.path.join(base_dir, "spam-data-12-s75-h25", "2")
    print(compute_quality_for_corpus(corpus_dir))
import os
from utils import read_classification_from_file
from confmat import BinaryConfusionMatrix

class BaseFilter():
    def __init__(self, train_email_dir:str, pos_tag:str, neg_tag:str):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        # self.train_email_dir_path = os.path.join(base_dir, train_email_dir)
        pass
    
    def train(self, train_email_dir):
        self.train_email_dir_path
        classification = read_classification_from_file(self.train_email_dir_path)
    def test(self, output_dir: str ):
        pass
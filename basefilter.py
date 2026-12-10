import os
from utils import read_classification_from_file
from confmat import BinaryConfusionMatrix

class BaseFilter():
    def __init__(self,   pos_tag:str, neg_tag:str):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.pos_tag = pos_tag
        self.neg_tag = neg_tag
        # self.train_email_dir_path = os.path.join(base_dir, train_email_dir)
        pass
    
    def train(self, train_email_dir):
    #         Vstupy 	Cesta k adresáři s ohodnocenými emaily, tj. adresář musí obsahovat soubor !truth.txt. (Pro jednoduché filtry je to jedno.)
    # Výstupy 	Nic.
    # Efekty 	Vytvoření a nastavení vnitřních datových struktur třídy, aby byly později využitelné metodou test(). 
        raise NotImplementedError
        self.train_email_dir_path
        classification = read_classification_from_file(self.train_email_dir_path)
    def test(self, output_dir: str ):
    #         Vstupy 	Cesta k adresáři s maily. (Adresář nebude obsahovat soubor !truth.txt.)
    # Výstupy 	Nic.
    # Efekty 	Vytvoří v zadaném adresáři soubor !prediction.txt. 
        raise NotImplementedError
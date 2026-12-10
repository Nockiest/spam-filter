import os


# HAS TOBE STILL TESTED!!
def read_classification_from_file(filename: str):
    classification_dict = {}
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            email_name, prediction = line.split()
            classification_dict[email_name] = prediction
    return classification_dict

def build_path(relative_dir,cur_dir=__file__):
    base_dir = os.path.dirname(os.path.abspath(cur_dir))
    self.train_email_dir_path = os.path.join(base_dir, relative_dir)

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    truth_path = os.path.join(base_dir, "spam-data-12-s75-h25", "1", "!truth.txt")
    classification = read_classification_from_file(truth_path)
    print(classification)



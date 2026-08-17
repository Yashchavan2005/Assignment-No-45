import pandas as pd

def CreateCsv(FileName):

    data= {
        "Name": ["Amit","Sagar","Pooja"],
        "Math": [85,90,78],
        "Science": [92,88,90],
        "English":[75,85,82]
    }

    df = pd.DataFrame(data)
    df.to_csv(FileName,index=False)


def main():
    CreateCsv("Student.csv")



if __name__ == "__main__":
    main()
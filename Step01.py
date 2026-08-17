import pandas as pd

def ReadCsv(Datapath):

    df = pd.read_csv(Datapath)

    return df 
    
def main():
    df = ReadCsv("Student.csv")
    
    print(df)

if __name__ == "__main__":
    main()
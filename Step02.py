import pandas as pd
import matplotlib.pyplot as plt

def ReadCsv(Datapath):
    df = pd.read_csv(Datapath)

    print(df)
    
    return df

def NormalizeMath(df):

    Min_value = df["Math"].min()
    Max_value = df["Math"].max()

    df["Math_Normalized"]=(
        (df["Math"]-Min_value) / (Max_value-Min_value)
    ) 

    print(df)

    return df 


def AddGender(df):

    df["Gender"] = ["Male","Male","Female"]

    return df 

def OneHotEncoding(df):
  
    df =pd.get_dummies(df,columns=["Gender"],dtype=int)

    print(df)

    return df 

def Average(df):

    Result = df.groupby("Gender")[["Math","Science","English"]].mean()

    print(Result)

    return df 

def PieChart(df):

    Sagar =df[df["Name"]== "Sagar"]

    Marks = [
        Sagar["Math"].values[0],
        Sagar["Science"].values[0],
        Sagar["English"].values[0]

    ]

    Subject = ["Math","Science","English"]

    plt.figure(figsize=(6,6))

    plt.pie(
        Marks,
        labels=Subject,
        autopct="%1.1f%%")

    plt.title("Sagar Subject Marks")

    plt.show(block=True)

    return df

def AddStatus(df):

    df["Total"] = df["Math"] + df["Science"]+df["English"]

    df["Status"]= df["Total"].apply(
        lambda x : "Pass" if x >= 250 else "Fail"

    )

    print(df)

    return df 

def Countpass(df):

    count = (df["Status"]=="Pass").sum()

    print("Number Of Student Passed:",count)

    return df

def CountFaill(df):

    count = (df["Status"]=="Fail").sum()

    print("Number Of Student Failled:",count)

    return df

def ExportCSV(df):

    df.to_csv("FinalStudent.csv",index=False)

    print("Final DataFrame Created Successfully")

    return df 

def Histogram(df):

    plt.hist(df["Math"])

    plt.xlabel("Math Marks")
    plt.ylabel("Number Of Students")
    plt.title("Distribution Of Math Marks")

    plt.show()

    return df 

def Replace(df):

    df = df.rename(columns={"Math": "Mathematics"})

    print(df)

    return df 

def Boxplot(df):

    plt.boxplot(df["English"])

    plt.ylabel("English Marks")

    plt.title("Distribution Of english Marks ")

    plt.show()

    return df 



    
def main():
    df = ReadCsv("Student.csv")

    df = NormalizeMath(df)

    df =AddGender(df)

    df = Average(df)

    df = PieChart(df)

    df = OneHotEncoding(df)

    df = AddStatus(df)

    df = Countpass(df)

    df = CountFaill(df)

    df = ExportCSV(df)

    df = Histogram(df)

    df = Replace(df)

    df =Boxplot(df)

   

  

   

if __name__ == "__main__":
    main()
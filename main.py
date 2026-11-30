import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sb
import numpy as np

class SalesDataAnalyzer:

    def __init__(self):
      self.data = None
      self.graph = None

    def load_dataset(self):
        try:
            print("*********************************")
            print("********** Load dataset **********")
            self.data = input("Enter the path of dateset (CSV file)")
            self.data = pd.read_csv(f'{self.data}')
            print("Dataset Load Sucessfully")
            return self.data
            
        except:
            print("Enter your valid data")  

    def explore_data(self):
        try:
            print("********************************")
            print("********** Explore Data **********")
            print("1. Displya the first 5 row") 
            print("2. Displya the last 5 row")
            print("3. Displya column name")      
            print("4. Displya data type")
            print("5. Basic info")
            print()

            choice = int(input("Enter your choice number (1-5)"))
            print()

            if choice == 1:
                head = self.data.head()
                print(head)
                print()

            elif choice == 2:
                tail = self.data.tail()
                print(tail)

            elif choice == 3:
                cols = self.data.columns
                print(cols)

            elif choice == 4:
                dt = self.data.dtypes
                print(dt)

            elif choice == 5:
                info = self.data.info()
                print(info)

            else:
                print("Invalid choice")  
        except:
            print("Enter your valid number")

    def data_frame(self):  
        try:
          
            print("=== DataFrame Operations ===")
            print("1. Sum of Sales")
            print("2. Top 5 Products with Highest Sales")
            print("3. Top 5 Products with Lowest Sales")
            print("4. Region with Highest Sales")
            print("5. Total Profit by Each Product")

            choice = int(input("Enter your choice number (1-5)"))
            print()


            if choice == 1 :
                print(self.data['TotalSales'].sum())

            elif choice == 2:
                print(self.data.groupby("Product")["TotalSales"].sum().nlargest(5))

            elif choice == 3:
                print(self.data.groupby("Product")["TotalSales"].sum().nsmallest(5))

            elif choice == 4:
                print(self.data.groupby("Region")["TotalSales"].sum().nlargest(1))

            elif choice == 5 :
                print(self.data.groupby('Product')['Profit'].sum())

            else:
                print("Invalid choice") 
        except:
                print("Enter your valid number")  


    def handal_missingdata(self):
        try:
            print("******************************")
            print("********** Handle Misssing Data *********")
            print("1. Display rows with missing values")
            print("2. Fill missing values with mean")
            print("3. Drop rows with missing values")
            print("4. Replace missing values with a specific value")

            choice = int(input("Enter your number (1-4)"))

            if choice == 1:
               if  self.data.isnull().empty:
                   print("No misssing values found in the dataset")
               else:
                   null = self.data.isnull()
                   print(null)    

            elif choice == 2:
                df = self.data.fillna(self.data.mean())
                print(df.head())

            elif choice == 3:
                print("Before Cleaning")
                print(df.isnull().sum())
                df = self.data.dropna()
                print("After Cleaning")
                print(df.isnull().sum())

            elif choice == 4:
                replace = input("Enter a value missing with replace")
                dt = self.data.fillna(replace)
                print(f"missing value replace {replace} with successfully")

            else:
                print("Invalid choice")
        except:
                print("Enter your valid number")

    def generate_statistics(self):
         
        try:
            print("******************************")
            print("********** Generate Statistics **********")
            print("1. Minimum Sales ")
            print("2. Maximum Sales ")
            print("3. Average of Sales ")
            print("4. Median of Sales ")
            print("5. Standard Deviation of Sales ")

            choice=int(input("Enter your choice number (1-5)"))

            if choice==1:
                print("=== Minimum Sales ===")
                print(self.ld_data['Sales'].min())

            elif choice==2:
                print("=== Maximum Sales ===")
                print(self.ld_data['Sales'].max())

            elif choice==3:
                print("=== Average of Sales ===")
                print(self.ld_data['Sales'].mean())

            elif choice==4:
                print("=== Median of Sales ===")
                print(self.ld_data['Sales'].median())
                
            elif choice==5:
                print("=== Standard Deviantion of Sales ===")
                print(self.ld_data['Sales'].std())
            else:
                print("Invalid choice")  
        
        except:
            print("Enter your valid number")

    def data_visulization(self):
        try:
           if self.data is None:
                print("Please Load the Dataset First!")
                return

           print("******************************")
           print("********** Data Visulization **********")
           print("1. Bar Plot")
           print("2. Line Plot")
           print("3. Scatter Plot")
           print("4. Pie Chart")
           print("5. Histogram")
           print("6. Stack Plot")

           choice = int(input("Enter your number (1-6)"))

           if choice == 1:

                column = input("Enter your column for x-axis (e.g. Product)")
                values = input("Enter numberic column for y-axis (e.g Sales)")

                if column in self.data.columns and values in self.data.columns:
                    data = self.data.groupby(column)[values].sum().sort_values(ascending=False)
                    ax=data.plot(kind="bar", title=f"{values} by {column}")
                    plt.xlabel(column)
                    plt.ylabel(values)
                    plt.xticks(rotation=45)
                    plt.tight_layout()
                    self.graph = ax.get_figure()
                    plt.show()
                    return self.graph
                else:
                    print("Invalid column name!")


           elif choice == 2:
                x = input("Enter X-axis column (e.g. Date): ")
                y = input("Enter Y-axis column (e.g. Sales): ")

                if x in self.data.columns and y in self.data.columns:
                    data = self.data.groupby(x)[y].sum().sort_index()
                    data.plot(kind="line", marker=".", title=f"{y} by {x}")
                    plt.xlabel(x)
                    plt.ylabel(y)
                    plt.grid(True, alpha=0.3)
                    plt.tight_layout()
                    plt.show()
                    return self.graph
                    
                else:
                    print("Invalid column name!")


           elif choice == 3:
                x = input("Enter X-axis column (e.g. Quantity): ")
                y = input("Enter Y-axis column (e.g. Sales): ")

                if x in self.data.columns and y in self.data.columns:
                    self.data.plot(kind="scatter", x=x, y=y, title=f"{y} vs {x}")
                    plt.xlabel(x)
                    plt.ylabel(y)
                    plt.grid(True, alpha=0.3)
                    plt.tight_layout()
                    plt.show()
                    return self.graph
                else:
                    print("Invalid column name!")


           elif choice == 4:
                column = input("Enter category column (e.g. Region): ")
                value = input("Enter numeric column (e.g. Sales): ")

                if column in self.data.columns and value in self.data.columns:
                    data = self.data.groupby(column)[value].sum()
                    data.plot(kind="pie", autopct="%1.2f%%", title=f"{value} by {column}")
                    plt.ylabel("")
                    plt.tight_layout()
                    plt.show()
                    return self.graph
                else:
                    print("Invalid column name!")

           elif choice == 5:
               column = input("Enter numeric column (e.g. Sales): ")

               if column in self.data.columns:
                    self.data[column].dropna().plot(
                        kind="hist", bins=10, edgecolor="black",
                        title=f"Distribution of {column}")
                    plt.xlabel(column)
                    plt.ylabel("Frequency")
                    plt.grid(axis="y", alpha=0.3)
                    plt.tight_layout()
                    plt.show()
                    return self.graph
               else:
                    print("Invalid column name!")


           elif choice == 6:
                required = ["Region", "Sales", "Profit"]

                if all(column in self.data.columns for column in required):
                    df = self.data.groupby("Region")[["Sales", "Profit"]].sum()
                    df.plot(kind="bar", stacked=True, title="Sales and Profit by Region")
                    plt.xlabel("Region")
                    plt.ylabel("Amount")
                    plt.tight_layout()
                    self.graph = plt.gcf()
                    plt.show()
                    return self.graph
                else:
                    print("CSV must contain Region, Sales, and Profit columns.")

           else:
                print("Invalid choice")     
        except:
                print("Enter your valid number")

    def save_visualization(self):
        try:
          if self.data is None:
              print("Load the dataset first")
              return
          
          filename = input("Enter your file name(e.g. employee_chart.png)")

          if not filename.lower().endswith(".png"):
              filename += ".png"

              plt.savefig(filename,bbox_inches = "tight")
              print(f"Visualization saved  as {filename}")
        except:
             print("Enter your valid number")


    def main_menu(self):
        while True:
            print()
            print("*************** Data Analysis & Visualization Program ***************")  
            print("1. Load Dataset")
            print("2. Explore Data")
            print("3. Perform Dataframe Operations")     
            print("4. Handal Missing Data")
            print("5. Generat Descriptive Statistics")
            print("6. Data Visualization")
            print("7. Save Visualization")
            print("8. Exit")
            print()

            choice = int(input("Enter your choice number (1-8)"))
            

            if choice == 1:
                self.load_dataset()

            elif choice == 2:
                self.explore_data()

            elif choice == 3:
                self.data_frame()

            elif choice == 4:
                self.handal_missingdata()

            elif choice == 5:
                self.generate_statistics()

            elif choice == 6:
                self.data_visulization()

            elif choice == 7:
                self.save_visualization()

            elif choice == 8:
                print("Exiting the program. Goodbye")
                break

            else:
                print("Invalid choice number")

    def __del__(self):
        pass

obj = SalesDataAnalyzer()
obj.main_menu()
    

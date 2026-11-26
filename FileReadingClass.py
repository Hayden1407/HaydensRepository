import csv

class FinanceFile:
    def __init__(self, fileName):
        self.fileName = fileName

    def readFile(self):
        rows = []
        with open(self.fileName, mode='r', newline='') as file:
            reader = csv.DictReader(file)

            for row in reader:
                rows.append(row)
        return rows

    def formatData(self):
        data = self.readFile()
        labels = []
        formattedData = {}
        firstRun = True
        if firstRun:
            for header in data[0].keys():
                labels.append(header)
                formattedData[header] = []
            firstRun = False
        for transaction in data:
            for i in range(len(transaction.items())):
                formattedData[labels[i]].append(list(transaction.items())[i][1])

        return formattedData

    def getHeaders(self):
        return list(self.formatData().keys())

    def getColumn(self, columnHeader):
        return list(self.formatData()[columnHeader])

    def findTransactionType(self, header, deductionCondition, additionCondition, transaction):
        #Deduction
        if transaction[header].lower() == deductionCondition.lower():
            return -1
        #Addition
        elif transaction[header].lower() == additionCondition.lower():
            return 1
        #Unknown
        else:
            return None

        
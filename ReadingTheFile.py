from FileReadingClass import FinanceFile

file = FinanceFile("C:\\Users\\hkuhn\\OneDrive\\Documents\\Capital One Files\\2026-11-25_MONEY...1686.csv")

#print(file.readFile()[0:3])

#for transactionData in file.readFile()[0:3]:
#    print(transactionData['Transaction Description'])

print(file.formatData().keys())

print(file.getColumn('Transaction Type')[0])
print(file.findTransactionType('Transaction Type','Debit','Credit',file.readFile()[0]))


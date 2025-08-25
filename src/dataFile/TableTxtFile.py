
from struct import *
import os.path

def ReadTypeFromFile(fi,typ,delimit=',',skipLines=0):
	fileObj = open(fi,"rt")
	try:
		fileLines = fileObj.readlines()
	finally:
		fileObj.close()
	numLines = []

	for i in range(skipLines):
		fileLines.pop(0)

	#Parse file into values
	lineCount = 0
	for line in fileLines:
		line = line.rstrip('\n')
		#print re.findall(',', line)
		linesplit = line.rsplit(delimit)

		#remove blanks from end of array
		while(len(linesplit) > 0 and len(linesplit[-1]) == 0):
			linesplit.pop()

		lineVals = map(typ, linesplit)
		#print lineVals
		#if(lineCount > 0): #ignore first line	
		numLines.append(lineVals)
		lineCount = lineCount + 1
	#print lineCount
	return numLines

class TableTxtFile:
	def __init__(self):
		self.filename = None	
		self.data = [[]]
		self.saveOnClose = 1
		self.cols = 0
		self.typ = float

	def __del__(self):
		if self.saveOnClose:
			self.Save()

	def Open(self,filename):
		self.filename = filename
		if not os.path.isfile(filename):
			fi = open(filename,"wt")
			fi.write("0.0")
			fi.close()
		self.data = ReadTypeFromFile(filename,self.typ,',',1)
		#print "read size",len(self.data), len(self.data[0])
		return 1

	def Save(self):
		#print "write size",self.NumRows(),self.NumCols()
		fi = open(self.filename,"wt")
		fi.write("v2txt format,"+self.typ.__name__+"\n")
		for row in self.data:
			firstVal = 1
			for val in row:
				if not firstVal: fi.write(",")
				fi.write(str(self.typ(val)))
				firstVal = 0
			fi.write("\n")
		return 1
	def SaveAs(self,filename):
		self.filename = filename
		return self.Save()

	def NumRows(self): return len(self.data)
	def NumCols(self):
		if len(self.data) == 0:
			return 0
		return len(self.data[0])
	def Clear(self):
		self.data[:] = []

	def PreallocateSize(self,rowsIn, colsIn):
		numColsChanged = (self.cols != colsIn)

		self.cols = colsIn
		if len(self.data) > rowsIn:
			self.data = self.data[0:rowsIn]
		while len(self.data) < rowsIn:
			temp = []
			for i in range(self.cols):
				temp.append(0.0);
			self.data.append(temp)

		if numColsChanged:
			for i in range(len(self.data)):
				if len(self.data[i]) > colsIn:
					self.data[i] = self.data[i][0:colsIn]
				while len(self.data[i]) < colsIn:
					self.data[i].append(0.0)

	def SetRow(self,rowNum, row):
		if rowNum >= len(self.data):
			self.PreallocateSize(rowNum+1,self.cols)
		self.data[rowNum] = row
	
	def SetCol(self,colNum, col):
		for i in range(len(col)):
			self.data[i][colNum] = col[i]

	def SetVal(self, rowNum, colNum, val):
		self.data[rowNum][colNum] = row

	def GetRow(self,rowNum):
		return self.data[rowNum]

	def GetCol(self,colNum):
		out = []
		for i in range(len(self.data)):
			out.append(self.data[i][colNum])		
		return out

	def GetVal(self,rowNum, colNum):
		return self.data[rowNum][colNum]

	def GetTable(self):
		return self.data

	def CreateTableOfThisType(self):
		out = TableTxtFile()
		out.saveOnClose = self.saveOnClose
		out.cols = self.cols
		out.typ = self.typ
		return out

def CreateTableTxtFloat(filename):
	table = TableTxtFile()
	table.typ = float
	table.Open(filename)
	return table
def CreateTableTxtInt(filename):
	table = TableTxtFile()
	table.typ = int
	table.Open(filename)
	return table
def CreateTableTxtStr(filename):
	table = TableTxtFile()
	table.typ = str
	table.Open(filename)
	return table
def CreateTableTxtForFile(filename):
	fi = open(filename,"r")
	header = fi.read(20)
	fi.close()
	if header[13:16] == 'str':
		return CreateTableTxtStr(filename)
	if header[13:16] == 'int':
		return CreateTableTxtInt(filename)
	if header[13:18] == 'float':
		return CreateTableTxtFloat(filename)
	
	raise Exception('Unrecognised encoding in txt table file')

if __name__ == "__main__":
	table = CreateTableTxtFloat("test.txt")
	table.PreallocateSize(10,5)
	#print table.data


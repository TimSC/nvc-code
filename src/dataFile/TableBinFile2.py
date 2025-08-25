
from struct import *
import os.path

class TableBinFile2:
	def __init__(self):
		self.fi = None
		self.readonly = 0
		self.expectVersion = 2
		self.rows = 0
		self.cols = 0
		self.fileWordSize = 0
		self.fileEncoding = 0
		self.fileBigEndian = 0
		self.headerLength = (7 * 4)
	def Open(self,filename):
		if type(self.fi) == file: self.fi.close()
		if os.path.isfile(filename):
			if self.readonly:
				self.fi = open(filename,"rb")
			else:
				self.fi = open(filename,"r+b")
		else:
			if self.readonly: return -1

			#Create fresh file with header
			print "Create new file"
			self.fi = open(filename,"wb")
			self.fi.write("v2bi")
			self.fi.write(pack('>i',self.expectVersion))
			self.fi.write(pack('>i',self.rows)) #Rows
			self.fi.write(pack('>i',self.cols)) #Cols
			self.fi.write(pack('>i',self.fileWordSize))
			self.fi.write(pack('>i',self.fileEncoding))
			self.fi.write(pack('>b',0x01 * self.fileBigEndian))
			self.fi.close()
			self.fi = open(filename,"r+b") #Reopen with reading enabled

		#Read header
		fileTypeCode = self.fi.read(4)
		if fileTypeCode != "v2bi":
			raise Exception('File is not a binary table')
		fileVersion = unpack('>i',self.fi.read(4))[0]
		self.rows = unpack('>i',self.fi.read(4))[0]
		self.cols = unpack('>i',self.fi.read(4))[0]
		self.fileWordSize = unpack('>i',self.fi.read(4))[0]
		self.fileEncoding = unpack('>i',self.fi.read(4))[0]
		self.fileBigEndian = ((unpack('>b',self.fi.read(1)))[0] & 0x01) != 0

		#print "fileVersion",fileVersion,"\trows",self.rows,"\ncols",self.cols
		#print "fileWordSize",self.fileWordSize,"\tfileEncoding",self.fileEncoding,"\tfileBigEndian",self.fileBigEndian
		if(fileVersion != self.expectVersion):
			raise Exception('Binary table has unexpected version number')
		return 1

	def Save(self):
		return 0
	def SaveAs(self,filename):
		return -1

	def NumRows(self): return self.rows
	def NumCols(self): return self.cols
	def Clear(self):
		self.rows = 0
		self.cols = 0
	def SetFileLength(self,newLength):
		#Check if file is long enough
		self.fi.seek(0,2) #End of file
		pos = self.fi.tell()
		if pos > newLength: return 0		

		#If necessary, increase size
		#print pos, newLength
		self.fi.seek(newLength)
		self.fi.write(pack('>b',0x00))

	def PreallocateSize(self,rowsIn, colsIn):
		self.cols = colsIn
		self.rows = rowsIn

		total = self.headerLength + self.rows * self.cols * self.fileWordSize
		self.SetFileLength(total)

		self.fi.seek(0)#Beginning of file
		self.fi.write("v2bi")
		self.fi.write(pack('>i',self.expectVersion))
		self.fi.write(pack('>i',self.rows)) #Rows
		self.fi.write(pack('>i',self.cols)) #Cols
		self.fi.write(pack('>i',self.fileWordSize))
		self.fi.write(pack('>i',self.fileEncoding))
		self.fi.write(pack('>b',0x01 * self.fileBigEndian))

	def GetWriteFormatStr(self, repeats):
		formatStr = None
		if self.fileBigEndian:
			endianStr = ">"
		else:
			endianStr = "<"
		if self.fileEncoding == 0:
			raise Exception('Unknown file encoding')
		if self.fileEncoding == 1: #Float
			if self.fileWordSize == 4:
				formatStr = "f"
			if self.fileWordSize == 8:
				formatStr = "d"
			if formatStr == None:
				raise Exception('Unknown word length encoding')
		if self.fileEncoding == 2: #Int
			if self.fileWordSize == 1:
				formatStr = "b"
			if self.fileWordSize == 2:
				formatStr = "h"			
			if self.fileWordSize == 4:
				formatStr = "i"			
			if self.fileWordSize == 8:
				formatStr = "q"	
			if formatStr == None:
				raise Exception('Unknown word length encoding')		

		return endianStr + formatStr * repeats

	def SetRow(self,rowNum, row):
		if self.readonly:
			raise Exception('Table in read only mode')
		if len(row) != self.cols: 
			raise Exception('Row length does not match expected number of columns')	
		if rowNum >= self.rows:	
			self.PreallocateSize(rowNum+1, self.cols)#Resize file to accomodate row

		startOffset = rowNum * self.cols * self.fileWordSize + self.headerLength;
		self.fi.seek(startOffset);
		formatStr = self.GetWriteFormatStr(self.cols)
	
		rawData = pack(formatStr,*row)
		self.fi.write(rawData)
		return 1
	
	def SetCol(self,colNum, col):
		if self.readonly:
			raise Exception('Table in read only mode')	
		if len(col) != self.rows: 
			raise Exception('Column length does not match expected number of rows')	
		if colNum < 0 or colNum >= self.cols:
			raise Exception('Column out of range')	

		for i in range(self.rows):
			offset = i * self.cols * self.fileWordSize + colNum * self.fileWordSize + self.headerLength
			self.fi.seek(offset)
			formatStr = self.GetWriteFormatStr(1)

			rawData = pack(formatStr,col[i])
			self.fi.write(rawData)
		return 1

	def SetVal(self, rowNum, colNum, val):
		if self.readonly:
			raise Exception('Table in read only mode')
		if colNum < 0 or colNum >= self.cols:
			raise Exception('Column out of range')	
		if rowNum < 0 or rowNum >= self.rows:
			raise Exception('Row out of range')	
		
		offset = colNum * self.fileWordSize + self.headerLength + rowNum * self.cols * self.fileWordSize
		self.fi.seek(offset)
		formatStr = self.GetWriteFormatStr(1)
		self.fi.write(pack(formatStr,val))
		return 1

	def GetRow(self,rowNum):
		if rowNum < 0 or rowNum >= self.rows:
			raise Exception('Row out of range ('+rowNum+" of "+self.rows+')')

		startOffset = rowNum * self.cols * self.fileWordSize + self.headerLength;
		self.fi.seek(startOffset);

		formatStr = self.GetWriteFormatStr(self.cols)
		#print formatStr
		rawData = self.fi.read(self.cols * self.fileWordSize)
		return unpack(formatStr,rawData)

	def GetCol(self,colNum):
		if colNum < 0 or colNum >= self.cols:
			raise Exception('Column out of range')	

		colOut = []
		for i in range(self.rows):
			offset = i * self.cols * self.fileWordSize + colNum * self.fileWordSize + self.headerLength
			self.fi.seek(offset)
			formatStr = self.GetWriteFormatStr(1)
			rawData = self.fi.read(self.fileWordSize)
			#print unpack("i",rawData)
			colOut.append(unpack(formatStr,rawData)[0])
		return colOut

	def GetVal(self,rowNum, colNum):
		if colNum < 0 or colNum >= self.cols:
			raise Exception('Column out of range')	
		if rowNum < 0 or rowNum >= self.rows:
			raise Exception('Row out of range')	

		offset = colNum * self.fileWordSize + self.headerLength + rowNum * self.cols * self.fileWordSize
		self.fi.seek(offset)
		formatStr = self.GetWriteFormatStr(1)
		rawData = self.fi.read(self.fileWordSize)
		return unpack(formatStr,rawData)[0]

	def GetTable(self):
		self.fi.seek(self.headerLength)
		formatStr = self.GetWriteFormatStr(self.rows * self.cols)
		rawData = self.fi.read(self.rows * self.cols * self.fileWordSize)
		unpacked = unpack(formatStr,rawData)
		out = []
		for i in range(self.NumRows()):
			out.append(unpacked[i*self.cols:(i+1)*self.cols])
		return out

	def CreateTableOfThisType(self):
		out = TableBinFile2()
		out.readonly = self.readonly
		out.fileWordSize = self.fileWordSize
		out.fileEncoding = self.fileEncoding
		out.fileBigEndian = self.fileBigEndian
		return out

def CreateBinTableFloat(filename, fileWordSize):
	table = TableBinFile2()
	if fileWordSize % 8 != 0:
		raise Exception('Word size not implemented, must be multiple of 8')
	table.fileWordSize = fileWordSize / 8
	table.fileEncoding = 1
	if not table.Open(filename):
		raise Exception('Error opening table')
	return table
def CreateBinTableInt(filename, fileWordSize):
	table = TableBinFile2()
	if fileWordSize % 8 != 0:
		raise Exception('Word size not implemented, must be multiple of 8')
	table.fileWordSize = fileWordSize / 8
	table.fileEncoding = 2
	if not table.Open(filename):
		raise Exception('Error opening table')
	return table
def CreateBinTableForFile(filename):
	if not os.path.isfile(filename):
		raise Exception('Not a file or file not found')
	table = TableBinFile2()
	if not table.Open(filename):
		raise Exception('Error opening table')
	return table

if __name__ == "__main__":
	table = CreateTableFloat("test.t2",32)
	table.PreallocateSize(10,20)

	col = []
	for i in range (table.NumRows()):
		col.append(-1)
	table.SetCol(1,col)

	#print table.NumCols()
	#row = []
	#for i in range (table.NumCols()):
	#	row.append(-1)
	#table.SetRow(1,row)	

	#table.SetVal(0,4,0)
	#print table.GetRow(0)
	#print table.GetVal(0,0)
	print table.GetTable()


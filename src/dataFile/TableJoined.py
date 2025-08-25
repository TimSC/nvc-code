
class TableJoined:
	def __init__(self):
		self.tables = []
	def append(self,table):
		self.tables.append(table)
	def NumRows(self): 
		total = 0
		for tab in self.tables:
			total = total + tab.NumRows()
		return total
	def NumCols(self):
		if len(self.tables) == 0:
			return 0
		return self.tables[0].NumCols()		
	def Clear(self):
		for tab in self.tables:
			tab.Clear()
	def PreallocateSize(self,rowsIn, colsIn):
		return -1
	def GetRow(self,rowNum):
		for tab in self.tables:
			if rowNum < tab.NumRows():
				return tab.GetRow(rowNum)
			rowNum = rowNum - tab.NumRows()
		raise Exception('Row out of bounds of joined table')
	def GetCol(self,colNum):
		col = []
		for tab in self.tables:
			tempcol = tab.GetCol(colNum)
			#print tempcol
			col.extend(tempcol)
		return col
	def GetVal(self,rowNum, colNum):
		for tab in self.tables:
			if rowNum < tab.NumRows():
				return tab.GetVal(rowNum,colNum)
			rowNum = rowNum - tab.NumRows()
		raise Exception('Row out of bounds of joined table')		
	def SetRow(self,rowNum, row):
		return -1
	def SetCol(self,colNum, col):
		return -1
	def SetVal(self, rowNum, colNum, val):
		return -1
	def GetTable(self):
		out = []
		for tab in self.tables:
			out.extend(tab.GetTable())
		return out
	def CreateTableOfThisType(self):
		return None

class TableJoinedVertical(TableJoined):
	pass

class TableJoinedHorizontal:
	def __init__(self):
		self.tables = []
	def append(self,table):
		self.tables.append(table)
	def NumRows(self): 
		if len(self.tables) == 0:
			return 0
		return self.tables[0].NumRows()
	def NumCols(self):
		total = 0
		for tab in self.tables:
			total = total + tab.NumCols()
		return total
	def Clear(self):
		for tab in self.tables:
			tab.Clear()
	def PreallocateSize(self,rowsIn, colsIn):
		return -1
	def GetRow(self,rowNum):
		row = []
		for tab in self.tables:
			temprow = tab.GetRow(rowNum)
			#print tempcol
			row.extend(temprow)
		return row
	def GetCol(self,colNum):
		for tab in self.tables:
			if colNum < tab.NumCols():
				return tab.GetCol(rowNum)
			colNum = colNum - tab.NumCols()
		raise Exception('Col out of bounds of joined table')
	def GetVal(self,rowNum, colNum):
		for tab in self.tables:
			if colNum < tab.NumCols():
				return tab.GetVal(rowNum,colNum)
			colNum = colNum - tab.NumCols()
		raise Exception('Col out of bounds of joined table')		
	def SetRow(self,rowNum, row):
		return -1
	def SetCol(self,colNum, col):
		return -1
	def SetVal(self, rowNum, colNum, val):
		return -1
	def GetTable(self):
		out = []
		for tab in self.tables:
			tempTable = tab.GetTable()
			if len(out) == 0:
				out = tempTable
			else:			
				for rowOut, rowTemp in zip(out, tempTable):
					row.extend(rowTemp)
		return out
	def CreateTableOfThisType(self):
		return None



class TableCached:
	def __init__(self, tableToCache):
		self.table = tableToCache
		self.numRows = None
		self.numCols = None
		self.rowCache = {}
		self.colCache = {}
	def NumRows(self): 
		if(self.numRows): return self.numRows
		return self.table.NumRows()
	def NumCols(self):
		if(self.numCols): return self.numCols
		return self.table.NumCols()	
	def Clear(self):
		self.table.Clear()
		self.numRows = None
		self.numCols = None
	def PreallocateSize(self,rowsIn, colsIn):
		self.table.PreallocateSize(rowsIn, colsIn)
		self.numRows = None
		self.numCols = None
	def GetRow(self,rowNum):
		if rowNum in self.rowCache:
			return self.rowCache[rowNum]
		row = self.table.GetRow(rowNum)
		self.rowCache[rowNum] = row
		return self.rowCache[rowNum]
	def GetCol(self,colNum):
		if colNum in self.colCache:
			return self.colCache[colNum]
		col = self.table.GetCol(colNum)
		self.colCache[colNum] = col
		return self.colCache[colNum]
	def GetVal(self,rowNum, colNum):
		if rowNum in self.rowCache:
			return self.rowCache[rowNum][colNum]
		row = self.table.GetRow(rowNum)
		self.rowCache[rowNum] = row
		return self.rowCache[rowNum][colNum]
	def SetRow(self,rowNum, row):
		self.numRows = None
		self.rowCache[rowNum] = row
		return self.table.SetRow(rowNum, row)
	def SetCol(self,colNum, col):
		self.colCache[rowNum] = col
		return self.table.SetCol(colNum, col)
	def SetVal(self, rowNum, colNum, val):
		if rowNum in self.rowCache:
			del self.rowCache[rowNum]
		if colNum in self.colCache:
			del self.colCache[colNum]
		return self.table.SetVal(rowNum, colNum, val)
	def GetTable(self):
		return self.table.GetTable()		
	def CreateTableOfThisType(self):
		return TableCached(self.table.CreateTableOfThisType())


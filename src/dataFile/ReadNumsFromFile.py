
def ReadNumsFromFile(fi,delimit=','):
	fileObj = open(fi,"rt")
	try:
		fileLines = fileObj.readlines()
	finally:
		fileObj.close()
	numLines = []

	#Parse file into values
	lineCount = 0
	for line in fileLines:
		line = line.rstrip('\n')
		#print re.findall(',', line)
		linesplit = line.rsplit(delimit)

		#remove blanks from end of array
		while(len(linesplit) > 0 and len(linesplit[-1]) == 0):
			linesplit.pop()

		lineVals = map(int, linesplit)
		#print lineVals
		#if(lineCount > 0): #ignore first line	
		numLines.append(lineVals)
		lineCount = lineCount + 1
	#print lineCount
	return numLines

def ReadDataFromFile(fi,delimit=','):
	fileObj = open(fi,"rt")
	try:
		fileLines = fileObj.readlines()
	finally:
		fileObj.close()
	numLines = []

	#Parse file into values
	lineCount = 0
	for line in fileLines:
		line = line.rstrip('\n')
		#print re.findall(',', line)
		linesplit = line.rsplit(delimit)

		#remove blanks from end of array
		while(len(linesplit) > 0 and len(linesplit[-1]) == 0):
			linesplit.pop()

		numLines.append(linesplit)
		lineCount = lineCount + 1
	#print lineCount
	return numLines

def GetColFromArray(input, colnum):
	out = []
	for line in input:
		out.append(line[colnum])
	return out

def TableToNumFloatTable(inp):
	out = []
	if type(inp) == list:
		for dim in inp:
			out.append(TableToNumFloatTable(dim))
	else:
		return float(inp)
	return out

def TableToNumIntTable(inp):
	out = []
	if type(inp) == list:
		for dim in inp:
			out.append(TableToNumIntTable(dim))
	else:
		return int(inp)
	return out

def RemoveQuotes(inp):
	if(inp[0]=='"'):
		inp = inp[1:]
	if(inp[-1]=='"'):
		inp = inp[0:-1]
	return inp


from TableTxtFile import *
from TableBinFile2 import *

def CreateTableForFile(filename):
	fi = open(filename,"r")
	header = fi.read(20)
	fi.close()
	if header[:4] == 'v2bi':
		return CreateBinTableForFile(filename)
	if header[:12] == 'v2txt format':
		return CreateTableTxtForFile(filename)

	#print "Found",header[:12],"in",filename
	raise Exception('Unrecognised encoding '+header[:12]+' in table file')



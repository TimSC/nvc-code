
import os
from crossvaltesting import InitCommonData

if __name__ == "__main__":
	InitCommonData()

	os.system("nice python crossvaltesting.py --trainculture=GBR --testculture=GBR --teststr=GBRGBR")
	os.system("nice python crossvaltesting.py --trainculture=IND --testculture=IND --teststr=INDIND")
	os.system("nice python crossvaltesting.py --trainculture=KEN --testculture=KEN --teststr=KENKEN")

	testStrs = ['GBRGBR','INDIND','KENKEN']

	print ""
	print "Final result summary"
	print "===================="

	for t in testStrs:
		print "Test",t
		fi = open("../data/outtable"+str(t).replace("'",'').replace(" ",'')+".csv")
		print fi.read()


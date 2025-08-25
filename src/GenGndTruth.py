import sys
import getopt
import random
sys.path.append("dataFile")
from TableTxtFile import *
from TableBinFile2 import *
from TableStoreFile import *
from ReadNumsFromFile import *
from Survey import *
from numpy import *

if __name__ == "__main__":
	#for arg in sys.argv:
	#	print arg

	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['groups=', 'survey=','info=','select=', 'out=','clipav'])

	except getopt.GetoptError:
		pass

	clipInfoFile = '../inputs/time_offsets.csv'
	selectGroups = [0]
	groupFile = "../data/groupsAssigned.t2"
	fps = 25.0
	outfeaturesFilename = 'selectedGnd.t2'
	firstSubjectInArgs = 1
	firstFeatureInArgs = 1
	firstSelectInArgs = 1
	outFile = 'outGrnTruth.t2'
	surveyFile = 'survey-thinking.t2'
	useClipAverage = 0
	
	for opt, arg in options:
	    if opt in ('--info'):
		clipInfoFile = arg
	    if opt in ('--groups'):
		groupFile = arg
	    if opt in ('--survey'):
		surveyFile = arg
	    if opt in ('--select'):
		if firstSelectInArgs:
			selectGroups = []
		firstSelectInArgs = 0
		selectGroups.append(int(arg))
	    if opt in ('--out'):
		outFile = arg
	    if opt in ('--clipav'):
		useClipAverage = 1

	#Get group assignments
	groupTable = CreateTableForFile(groupFile)
	#print groupTable.GetTable()
	groupMap, subjectToGroup = {}, {}
	for row in groupTable.GetTable():
		groupId = int(row[1])
		if groupId not in groupMap:
			groupMap[groupId] = []
		if row[0] not in subjectToGroup:
			subjectToGroup[row[0]] = []
		groupMap[groupId].append(row[0])
		subjectToGroup[row[0]].append(groupId)
	#print groupMap
	
	#Load clip info
	clipInfo = ReadDataFromFile(clipInfoFile)
	clipInfo.pop(0)

	clipsForSubject = {}
	for line in clipInfo:
		clipId = line[0][1:-5]
		startTime = float(line[1])
		duration = float(line[2])
		originalType = line[3][1:-1]
		subjectId = line[4][1:10]
		groupForSubject = subjectToGroup[subjectId]
		if subjectId not in clipsForSubject:
			clipsForSubject[subjectId] = []
		clipsForSubject[subjectId].append([clipId,startTime,duration])

	
	#Human survey	
	surveyTable = CreateTableForFile(surveyFile)
	avClipScores = {}
	for i in range(surveyTable.NumRows()):
		row = surveyTable.GetRow(i)
		#print row
		clipId = row[0]
		clipAvScore = float(row[1])
		avClipScores[clipId] = clipAvScore

	#ratings,locations = GetSurveyData()
	#ratingsOnCategory = ratings[categoryName]
	#print ratingsOnCategory.keys()
	
	gndTruthVals = []
	
	#Output selected group to single feature file plus ground truth
	for groupNum in selectGroups:
		subjectsInGroup = groupMap[groupNum]
		warnedOfSubject = []
		for person in subjectsInGroup:

			for clip in clipsForSubject[person]:
				clipId = clip[0]
				avRating = avClipScores[clipId]
				startFrame = int(round(clip[1] * fps))
				endFrame = int(round((clip[1] + clip[2]) * fps))
				#print person,clip[0],startFrame,endFrame

				if not useClipAverage:
					for frame in range(startFrame, endFrame+1):
						gndTruthVals.append(avRating)

				if useClipAverage:
					gndTruthVals.append(avRating)

	gndTruth = CreateTableTxtFloat(outFile)
	gndTruth.PreallocateSize(1,1)
	gndTruth.SetRow(0, gndTruthVals)
	#print "out table size",gndTruth.NumRows(),gndTruth.NumCols()


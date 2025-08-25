import sys
import getopt
import random
sys.path.append("dataFile")
from TableTxtFile import *
from TableBinFile2 import *
from TableStoreFile import *
from ReadNumsFromFile import *
from OnlineStats import *
from numpy import *

class Hist:
	def __init__(self):
		av = 0.0
		binRange = 4.0
		num = 5
		#binHalfWidth = 0.5 / float(num-1)
		self.bins = []
		self.count = []
		for i in range(num):
			binCentre = av + float(i) / float(num-1) - binRange / 2.0
			self.bins.append(binCentre)
			self.count.append(0)
		self.bins = array(self.bins)
		
		self.total = 0
 
	def Data(self,x):
		mi = argmin(fabs(self.bins - x))
		#print mi
		#for bin in self.bins:
		#	print bin
		self.count[mi] = self.count[mi] + 1
		self.total = self.total + 1
		#for cou in self.count:
		#	print cou

	def GetFeature(self):
		if self.total == 0:
			return self.count
		norm = array(self.count)
		return norm / float(self.total)

class HistAvVar(Hist):
	def __init__(self):
		Hist.__init__(self)
		self.stats = OnlineVariance()
 
	def Data(self,x):
		Hist.Data(self,x)
		self.stats.Data(x)

	def GetFeature(self):
		histF = list(Hist.GetFeature(self))
		histF.append(self.stats.mean)
		histF.append(self.stats.Variance())
		return histF

if __name__ == "__main__":
	#for arg in sys.argv:
	#	print arg

	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['groups=', 'info=', 'features=', 'subject=', 'select=', 'out=', 'clipav'])

	except getopt.GetoptError:
		pass

	clipInfoFile = '../inputs/time_offsets.csv'
	selectGroups = [0]
	groupFile = "../data/groupsAssigned.t2"
	features = ['featureswhitened.t2']
	fps = 25.0
	subjects = ['conv1.008']
	outfeaturesFilename = 'selectedFeatures.t2'
	firstSubjectInArgs = 1
	firstFeatureInArgs = 1
	firstSelectInArgs = 1
	useClipAverage = 0 
	
	for opt, arg in options:
	    if opt in ('--info'):
		clipInfoFile = arg
	    if opt in ('--groups'):
		groupFile = arg
	    if opt in ('--features'):
		if firstFeatureInArgs:
			features = []
		firstFeatureInArgs = 0
		features.append(arg)
	    if opt in ('--subject'):
		if firstSubjectInArgs:
			subjects = []
		firstSubjectInArgs = 0
		subjects.append(arg)
	    if opt in ('--select'):
		if firstSelectInArgs:
			selectGroups = []
		firstSelectInArgs = 0
		selectGroups.append(int(arg))
	    if opt in ('--out'):
		outfeaturesFilename = arg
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
		clipId = line[0][1:-1]
		startTime = float(line[1])
		duration = float(line[2])
		originalType = line[3][1:-1]
		subjectId = line[4][1:10]
		groupForSubject = subjectToGroup[subjectId]
		if subjectId not in clipsForSubject:
			clipsForSubject[subjectId] = []
		clipsForSubject[subjectId].append([clipId,startTime,duration])

	#Reading features from file
	numCols = -1
	featuresForSubjects = {}
	for i in range(len(subjects)):
		sub = subjects[i]
		featureTable = CreateTableForFile(features[i])
		numCols = featureTable.NumCols()
		featuresForSubjects[sub] = featureTable

	outfeatures = CreateBinTableFloat(outfeaturesFilename,32)
	outColWidthSet = 0

	#Output selected group to single feature file plus ground truth
	for groupNum in selectGroups:
		subjectsInGroup = groupMap[groupNum]
		#print (subjectsInGroup)
		warnedOfSubject = []
		for person in subjectsInGroup:

			if person not in featuresForSubjects:
				if person not in warnedOfSubject:
					print "Warning: features for "+person+" not found"
					warnedOfSubject.append(person)
				continue
		
			count = 0
			for clip in clipsForSubject[person]:
				clipId = clip[0]
				startFrame = int(round(clip[1] * fps))
				endFrame = int(round((clip[1] + clip[2]) * fps))
				print person,clip[0],startFrame,endFrame,count,size(clipsForSubject[person])
				features = featuresForSubjects[person]

				if not useClipAverage:
					for frame in range(startFrame, endFrame+1):
						if not outColWidthSet:
							outfeatures.PreallocateSize(0,features.NumCols())
							outColWidthSet = 1
						outfeatures.SetRow(outfeatures.NumRows(), features.GetRow(frame))

				if useClipAverage:
					avRow = []
					for frame in range(startFrame, endFrame+1):
						#print frame
						row = features.GetRow(frame)
						while len(avRow) < len(row):
							#avRow.append(Hist());
							avRow.append(HistAvVar());
							
						for fnum in range(len(row)):
							avRow[fnum].Data(row[fnum])

					avScores = []
					for av in avRow:
						feature = av.GetFeature()
						avScores.extend(feature)
					if not outColWidthSet:
						outfeatures.PreallocateSize(0,len(avScores))
						outColWidthSet = 1
					outfeatures.SetRow(outfeatures.NumRows(), avScores)

				count = count + 1
	
	print "Feature output size",outfeatures.NumRows(), outfeatures.NumCols()




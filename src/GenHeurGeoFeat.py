import sys
import getopt
sys.path.append("dataFile")
from TrackingFile import *
from TableTxtFile import *
from TableBinFile2 import *
import math
from OnlineStats import *
from numpy import *

def CalcDist(a,b):
	return ((a['pos'][0]-b['pos'][0])**2.0 + (a['pos'][1] - b['pos'][1])**2.0)**0.5

def CalcDist2(a,bx,by):
	return ((a['pos'][0]-bx)**2.0 + (a['pos'][1] - by)**2.0)**0.5

def VecSubtract(a,b):
	return [b['pos'][0]-a['pos'][0],b['pos'][1]-a['pos'][1]]

def AveragePosition(points):
	statsx = OnlineVariance()
	statsy = OnlineVariance()
	for point in points:
		statsx.Data(point['pos'][0])
		statsy.Data(point['pos'][1])
	return statsx.mean, statsy.mean

class GeoHeurFeat:
	def __init__(self, tracking):
		self.disabledFeatures = []

		#Map our features to mind reading
		self.featureIdMap = {}
		self.featureIdMap[1] = 181;
		self.featureIdMap[2] = 6196;
		self.featureIdMap[3] = 1529;
		self.featureIdMap[4] = 7138;
		self.featureIdMap[5] = 598;
		self.featureIdMap[6] = 10119;
		self.featureIdMap[7] = 8585;
		self.featureIdMap[8] = 2387;
		self.featureIdMap[9] = 1764;
		self.featureIdMap[10] = 9422;
		self.featureIdMap[11] = 12248;
		self.featureIdMap[12] = 10045;
		self.featureIdMap[13] = 560;
		self.featureIdMap[14] = 846;
		self.featureIdMap[15] = 442;
		self.featureIdMap[16] = 6718;
		self.featureIdMap[17] = 11437;
		self.featureIdMap[18] = 12954;
		self.featureIdMap[19] = 10244;
		self.featureIdMap[20] = 804;
		self.featureIdMap[21] = 11344;
		self.featureIdMap[22] = 8132;
		self.featureIdMap[23] = 11406;
		self.featureIdMap[24] = 10288;

		#Additional tracking points instead of using appearance based mouth features
		self.featureIdMap[25] = 3042;
		self.featureIdMap[26] = 2247;
		self.featureIdMap[27] = 6772;
		self.featureIdMap[28] = 6743;		

		print "Calc neutral/average lengths"
		avLengthStats = {}
		statsnap7, statsnap8 = OnlineVariance(),OnlineVariance()
		d11to21neutralstats, d1to17neutralstats, d12to23neutralstats = OnlineVariance(),OnlineVariance(),OnlineVariance()
		for frameNum, line in tracking.data.iteritems():
			ax, ay = AveragePosition([line[self.featureIdMap[7]], line[self.featureIdMap[13]],\
			line[self.featureIdMap[5]],line[self.featureIdMap[14]],\
			line[self.featureIdMap[8]],line[self.featureIdMap[16]],\
			line[self.featureIdMap[6]],line[self.featureIdMap[15]] ])

			statsnap7.Data(CalcDist2(line[self.featureIdMap[7]],ax,ay))
			statsnap8.Data(CalcDist2(line[self.featureIdMap[8]],ax,ay))

			d11to21neutralstats.Data(CalcDist(line[self.featureIdMap[11]],line[self.featureIdMap[21]]))
			d1to17neutralstats.Data(CalcDist(line[self.featureIdMap[1]],line[self.featureIdMap[17]]))
			d12to23neutralstats.Data(CalcDist(line[self.featureIdMap[12]],line[self.featureIdMap[23]]))

		self.nap7 = statsnap7.mean
		self.nap8 = statsnap8.mean
		self.d11to21neutral = d11to21neutralstats.mean
		self.d1to17neutral = d1to17neutralstats.mean
		self.d12to23neutral = d12to23neutralstats.mean

	def CalcFeatures(self, tracking, frameNum):
		line = tracking.data[frameNum]
		frameFeatures = []
		#Head yaw
		d9to10 = CalcDist(line[self.featureIdMap[9]],line[self.featureIdMap[10]]);
		d11tod12 = CalcDist(line[self.featureIdMap[11]],line[self.featureIdMap[12]]);
		headYaw = d9to10 / d11tod12;
		if 0 not in self.disabledFeatures:
			frameFeatures.append(headYaw);
		else:
			frameFeatures.append(0.0)	
		
		#Head pitch
		if (frameNum - 1 in tracking.data) and (1 not in self.disabledFeatures):
			prevFrame = tracking.data[frameNum - 1]
			prevId = self.featureIdMap[4]
			if prevId in prevFrame:
				headPitch = line[prevId]['pos'][1] - prevFrame[prevId]['pos'][1]
				frameFeatures.append(headPitch)
			else:
				frameFeatures.append(0.0)
		else:
			frameFeatures.append(0.0)

		#Head roll
		dp9p11x = line[self.featureIdMap[9]]['pos'][0] - line[self.featureIdMap[11]]['pos'][0];
		dp9p11y = line[self.featureIdMap[9]]['pos'][1] - line[self.featureIdMap[11]]['pos'][1];
		if dp9p11x == 0.0 or 2 in self.disabledFeatures:
			frameFeatures.append(0.0)
		else:
			frameFeatures.append(math.atan(dp9p11y/dp9p11x))

		#Eyebrow raise
		d11to21 = CalcDist(line[self.featureIdMap[11]],line[self.featureIdMap[21]])
		d1to17 = CalcDist(line[self.featureIdMap[1]],line[self.featureIdMap[17]])
		d12to23 = CalcDist(line[self.featureIdMap[12]],line[self.featureIdMap[23]])
		eyebrowRaise = (d11to21 + d1to17 + d12to23) / (self.d11to21neutral + self.d1to17neutral + self.d12to23neutral)
		if 3 not in self.disabledFeatures:
			frameFeatures.append(eyebrowRaise)
		else:
			frameFeatures.append(0.0)

		#Calc average mouth pos point A
		ax, ay = AveragePosition([line[self.featureIdMap[7]], line[self.featureIdMap[13]],\
		line[self.featureIdMap[5]],line[self.featureIdMap[14]],\
		line[self.featureIdMap[8]],line[self.featureIdMap[16]],\
		line[self.featureIdMap[6]],line[self.featureIdMap[15]] ])

		#Lip pull
		ap7 = CalcDist2(line[self.featureIdMap[7]],ax,ay)
		ap8 = CalcDist2(line[self.featureIdMap[8]],ax,ay)
		lipPull = ((ap7 + ap8) - (self.nap7 + self.nap8)) / (self.nap7 + self.nap8)
		if 4 not in self.disabledFeatures:
			frameFeatures.append(lipPull)
		else:
			frameFeatures.append(0.0)

		#Lips part
		#Approximate by area of mouth using inner lips
		horMouth = CalcDist(line[self.featureIdMap[26]],line[self.featureIdMap[28]])
		vertMouth = CalcDist(line[self.featureIdMap[25]],line[self.featureIdMap[27]])
		if 5 not in self.disabledFeatures:
			frameFeatures.append(0.5 * horMouth * vertMouth)
		else:
			frameFeatures.append(0.0)

		#Home brew gaze features
		#(11to12 dot 11to1) / |11to12| right eye hori
		v11to12 = VecSubtract(line[self.featureIdMap[11]],line[self.featureIdMap[12]])
		v11to1 = VecSubtract(line[self.featureIdMap[11]],line[self.featureIdMap[1]])
		rdot = dot(array(v11to12),array(v11to1))
		reyeScale = CalcDist(line[self.featureIdMap[11]],line[self.featureIdMap[12]])
		rhori = rdot
		if(reyeScale != 0.0): rhori = rhori / reyeScale
		if 6 not in self.disabledFeatures:
			frameFeatures.append(rhori)
		else:
			frameFeatures.append(0.0)

		#(9to10 dot 9to2) / |9to10| left eye hori
		v9to10 = VecSubtract(line[self.featureIdMap[9]],line[self.featureIdMap[10]])
		v9to2 = VecSubtract(line[self.featureIdMap[9]],line[self.featureIdMap[2]])
		ldot = dot(array(v9to10),array(v9to2))
		leyeScale = CalcDist(line[self.featureIdMap[9]],line[self.featureIdMap[10]])
		lhori = ldot
		if(leyeScale != 0.0): lhori = lhori / leyeScale
		if 7 not in self.disabledFeatures:
			frameFeatures.append(lhori)
		else:
			frameFeatures.append(0.0)		

		#Mean hori
		if 8 not in self.disabledFeatures:
			frameFeatures.append(0.5 * (rhori + lhori))
		else:
			frameFeatures.append(0.0)

		#|(11to12 cross 11to1)| / |11to12| right eye vert
		v11to12.append(0.0)
		v11to1.append(0.0)
		lcross = cross(array(v11to12),array(v11to1))
		rvert = sqrt(sum(square(lcross)))
		if(reyeScale != 0.0): rvert /= reyeScale
		if 9 not in self.disabledFeatures:
			frameFeatures.append(rvert)
		else:
			frameFeatures.append(0.0)

		#|(9to10 cross 9to2)| / |9to10| left eye vert
		v9to2.append(0.0)
		v9to10.append(0.0)
		rcross = cross(array(v9to10),array(v9to2))
		lvert = sqrt(sum(square(rcross)))
		if(leyeScale != 0.0): lvert = lvert / leyeScale
		if 10 not in self.disabledFeatures:
			frameFeatures.append(lvert)
		else:
			frameFeatures.append(0.0)

		#Mean vert
		if 11 not in self.disabledFeatures:
			frameFeatures.append(0.5 * (rvert + lvert));	
		else:
			frameFeatures.append(0.0)

		return frameFeatures


if __name__ == "__main__":
	#for arg in sys.argv:
	#	print arg

	try:
		options, remainder = getopt.getopt(sys.argv[1:], '', ['tracking=', 'trackids=', 'outfeat=', 'disable='])

	except getopt.GetoptError:
		pass

	trackingFile = "../inputs/1008.csv"
	idFile = "trackingids.t2"
	outFile = "features.t2"
	disabledFeatures = []

	for opt, arg in options:
	    if opt in ('--tracking'):
		trackingFile = arg
	    if opt in ('--trackids'):
		idFile = arg
	    if opt in ('--outfeat'):
		outFile = arg
	    if opt in ('--disable'):
		disabledFeatures.append(int(arg))

	print "Disabled features" + str(disabledFeatures)

	print "Loading tracking IDs"
	out = CreateTableTxtInt(idFile)
	ids = out.GetRow(0)

	print "Opening Tracking file"
	tracking = TrackingFile()
	tracking.Open(trackingFile)
	#print tracking.GetIds()

	geoHeurFeat = GeoHeurFeat(tracking)
	geoHeurFeat.disabledFeatures = disabledFeatures

	#Open output file
	outTable = CreateBinTableFloat(outFile, 32)

	print "Process frames"
	firstRow = 1
	for frameNum, line in tracking.data.iteritems():
		
		frameFeatures = geoHeurFeat.CalcFeatures(tracking,frameNum)

		#row.append(dist)		

		#print frameNum, (frameFeatures)
		if firstRow:
			outTable.PreallocateSize(len(tracking.data), len(frameFeatures))
		outTable.SetRow(frameNum, frameFeatures)
		firstRow = 0
		#if frameNum > 5:
		#	exit(0)
	print "Feature output size",outTable.NumRows(), outTable.NumCols()


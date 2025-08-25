#Makefile for Mlearn wrapper for OpenCV learning

all: mltest opencvml.so

mltest: OpencvMLearnTests.cpp OpencvMLearn.h OpencvMLearn.cpp
	g++ OpencvMLearnTests.cpp OpencvMLearn.cpp -Wall -g -I/usr/include/opencv -lml -I/usr/include/python2.6 -lboost_python-mt-py26 `python2.6-config --libs` -o mltest

opencvml.so: OpencvMLearn.cpp OpencvMLearn.h
	g++ OpencvMLearn.cpp -Wall -g -I/usr/include/opencv -lml -I/usr/include/python2.6 -lboost_python-mt-py26 `python2.6-config --libs` --shared -o opencvml.so


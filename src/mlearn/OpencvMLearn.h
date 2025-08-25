#ifndef OPENCV_MLEARN_H
#define OPENCV_MLEARN_H

//An object oriented wrapper around OpenCV Machine Learning library

/*
Copyright (c) 2010, Tim Sheerman-Chase
All rights reserved.

#Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.
    * Neither the name of the University of Surrey nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
*/

//Typical build commands:
//g++ OpencvMLearnTests.cpp OpencvMLearn.cpp -Wall -g -I/usr/include/opencv -lml -I/usr/include/python2.6 -lboost_python-mt-py26 `python2.6-config --libs` -o mltest
//g++ OpencvMLearn.cpp -Wall -g -I/usr/include/opencv -lml -I/usr/include/python2.6 -lboost_python-mt-py26 `python2.6-config --libs` --shared -o opencvml.so

#include <ml.h>
#include <stdio.h>
#include <iostream>
#include <vector>
using namespace std;

#define NUM_CLASSES 4 //This is the default and can be changed after the object is instantiated
#define ENABLE_PYTHON_INTERFACE

#ifdef ENABLE_PYTHON_INTERFACE
#include <boost/python/module.hpp>
#include <boost/python/def.hpp>
#include <boost/python/class.hpp>
#include <boost/python/list.hpp>
#include <boost/python/enum.hpp>
using namespace boost::python;
#endif //ENABLE_PYTHON_INTERFACE

class BaseModel
{
public:
	virtual int Train(CvMat* dataTrain, CvMat* responsesTrain, 
		CvMat *sampleMask=0, CvMat *featureMask=0) = 0;
	virtual vector<double> Predict(CvMat* dataTest) = 0;

	virtual int Train(const vector<vector<double> > &dataTrain, 
                          const vector<double> &responsesTrain);
	virtual int Train(const vector<vector<double> > &dataTrain, 
                          const vector<double> &responsesTrain, 
                          const vector<bool> &sampleMask, 
                          const vector<bool> &featureMask);
	virtual vector<double> Predict(vector<vector<double> > &dataTest);

	virtual int Save(const char *filename) {return -1;}
	virtual int Load(const char *filename) {return -1;}

	#ifdef ENABLE_PYTHON_INTERFACE
	virtual int PyTrain(boost::python::list data, boost::python::list responses);
	virtual int PyTrainExtra(boost::python::list data, boost::python::list responses,
		boost::python::list sampleMask, boost::python::list featureMask);
	virtual boost::python::list PyPredict(boost::python::list features);
	#endif //ENABLE_PYTHON_INTERFACE

};

//***************************************************************

class Boost : public BaseModel
{
public:
	CvBoost boost;
	int classCount;
	int boostAlg;
	int inputIsCategorial;
	int numWeak, weightTrimRate, maxDepth;
	bool useSurrogates;

	Boost() : BaseModel()
	{
		//Boost types DISCRETE=0, REAL=1, LOGIT=2, GENTLE=3
		boostAlg = CvBoost::GENTLE;
		classCount = NUM_CLASSES;
		inputIsCategorial = 1;
		numWeak = 100;
		weightTrimRate = 0.95;
		maxDepth = 5;
		useSurrogates = false;
	}

	int Train(CvMat* dataTrain, CvMat* responsesTrain, 
		CvMat *sampleMask=0, CvMat *featureMask=0);
	vector<double> Predict(CvMat* data);

	virtual int Save(const char *filename)
	{
		boost.save(filename);
		return 1;
	}
	virtual int Load(const char *filename)
	{
		boost.load(filename);
		return 1;
	}
};

//*************************************************************************

class RandomTree : public BaseModel
{
public:
	CvRTrees rtree;
	int regressionMode;
	int maxDepth;
	int minSampleCount;
        float regressionAccuracy; 
	bool useSurrogates;
        int maxCategories;
	const float* priors;
        bool calcVarImportance;
        int nactiveVars;
	int maxTreeCount;
        float forestAccuracy;
	int termcritType;

	RandomTree()
	{
		regressionMode = 0;
		maxDepth = 10;
		minSampleCount = 10;
		regressionAccuracy = 0.0f; 
		useSurrogates = false;
		maxCategories = 15;
		priors = 0;
		calcVarImportance = true;
		nactiveVars = 4;
		maxTreeCount = 100;
		forestAccuracy = 0.01f;
		termcritType = CV_TERMCRIT_ITER;
	}
	int Train(CvMat* dataTrain, CvMat* responsesTrain, 
		CvMat *sampleMask=0, CvMat *featureMask=0);
	vector<double> Predict(CvMat* dataTest);

	int GetNumberOfTrees()
	{
		return rtree.get_tree_count();
	}
	virtual int Save(const char *filename)
	{
		rtree.save(filename);
		return 1;
	}
	virtual int Load(const char *filename)
	{
		rtree.load(filename);
		return 1;
	}

};

class RandomTreeReg : public RandomTree
{
public:
	RandomTreeReg() : RandomTree()
	{
		regressionMode = 1;
	}
};

class RandomTreeCla : public RandomTree
{
public:
	RandomTreeCla() : RandomTree()
	{
		regressionMode = 0;
	}
};

//******************************************************************

class MultiLayerPerceptron : public BaseModel
{
public:
	CvANN_MLP mlp;
	int class_count;
	int learnMode;
	double param1;
	int activFunc;

	MultiLayerPerceptron()
	{
		class_count = NUM_CLASSES;
		learnMode = CvANN_MLP_TrainParams::RPROP;
		param1 = 0.01;
		activFunc = CvANN_MLP::SIGMOID_SYM;
	}

	int Train(CvMat* dataTrain, CvMat* responsesTrain, 
		CvMat *sampleMask=0, CvMat *featureMask=0);
	vector<double> Predict(CvMat* data);

	virtual int Save(const char *filename)
	{
		mlp.save(filename);
		return 1;
	}
	virtual int Load(const char *filename)
	{
		mlp.load(filename);
		return 1;
	}
};

//******************************************************************

class Svm : public BaseModel
{
public:
	CvSVM svm;
	int svmAlg, kernel;
	double degree,gamma,coef0,C, nu, p;

	Svm()
	{
		//C_SVC, NU_SVC, ONE_CLASS, EPS_SVR, NU_SVR
		svmAlg = CvSVM::C_SVC;
		//LINEAR, POLY, RBF, SIGMOID
		kernel = CvSVM::RBF;
		degree=3.0;
		gamma=1.0;
		coef0=0.0;
		C=1.0;
		nu=0.5;
		p=0.1;
	}
	int Train(CvMat* dataTrain, CvMat* responsesTrain, 
		CvMat *sampleMask=0, CvMat *featureMask=0);
	vector<double> Predict(CvMat* dataTest);

	virtual int Save(const char *filename)
	{
		svm.save(filename);
		return 1;
	}
	virtual int Load(const char *filename)
	{
		svm.load(filename);
		return 1;
	}

};

//*********************************************************

#ifdef ENABLE_PYTHON_INTERFACE

enum PySvmAlg {C_SVC = CvSVM::C_SVC, 
	NU_SVC = CvSVM::NU_SVC, 
	ONE_CLASS = CvSVM::ONE_CLASS, 
	EPS_SVR = CvSVM::EPS_SVR, 
	NU_SVR = CvSVM::NU_SVR};

enum PySvmKernel {LINEAR = CvSVM::LINEAR, 
	POLY = CvSVM::POLY, 
	RBF = CvSVM::RBF, 
	SIGMOID = CvSVM::SIGMOID};

enum PyBoostAlg {
	DISCRETE=CvBoost::DISCRETE, 
	REAL=CvBoost::REAL, 
	LOGIT=CvBoost::LOGIT, 
	GENTLE=CvBoost::GENTLE};

#endif //ENABLE_PYTHON_INTERFACE

#endif //OPENCV_MLEARN_H


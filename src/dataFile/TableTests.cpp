
//***********************************************************

#include "TableBin2Factory.h"

#define TEST_ROWS 20
#define TEST_COLS 10
#define LOCAL_TYPE1 double
#define LOCAL_TYPE2 float

int main()
{
	vector<LOCAL_TYPE1> test;
	for(unsigned int i=0;i<TEST_COLS;i++)
	{
		test.push_back((LOCAL_TYPE1)i+0.51);
	}

	//boost::shared_ptr<class TableInterface> table = TableBin2Factory::CreateTableFloat32("test.t2");
	boost::shared_ptr<class TableInterface> table = TableBin2Factory::CreateTableFloat64("test.t2");
	//boost::shared_ptr<class TableInterface> table = TableBin2Factory::CreateTableInt32("test.t2");
	//boost::shared_ptr<class TableInterface> table = TableBin2Factory::CreateTableInt16("test.t2");
	//boost::shared_ptr<class TableInterface> table = TableBin2Factory::CreateTableInt8("test.t2");
	//boost::shared_ptr<class TableInterface> table = TableBin2Factory::CreateTableForFile("test.t2");

	/*cout << "Resize" << endl;
	table->PreallocateSize(TEST_ROWS,TEST_COLS);

	cout << "Setting data" << endl;
	for(unsigned int i=0;i<TEST_ROWS;i++)
	{
		//cout << i << endl;
		table->SetRow(i,test);
	}*/
	
	vector<LOCAL_TYPE2> test2;
	for(int i=0;i<table->NumRows();i++)
	{
		cout << i << "\t";
		table->GetRow(i,test2);
		cout << test2.size() << "\t";
		if(test2.size() > 3)
			cout << test2[0] << "\t" << test2[1] << "\t" << test2[2];
		cout << endl;
	}

	
	

	return 0;
}


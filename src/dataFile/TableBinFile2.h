
#ifndef TABLE_BIN_FILE2_H
#define TABLE_BIN_FILE2_H

#include <iostream>
#include <fstream>
#include <string>
using namespace std;
#include "TableBase2.h"
#ifdef _MSC_VER
#ifndef uint32_t
#define uint32_t unsigned __int32
#endif //uint32_t
#ifndef int32_t
#define int32_t __int32
#endif //int32_t
#ifndef int16_t
#define int16_t __int16
#endif //int16_t
#ifndef int8_t
#define int8_t __int8
#endif //int8_t
#include <winsock2.h>
#pragma comment(lib, "ws2_32.lib")
#else //not _MSC_VER
#include <stdint.h>
#include <netinet/in.h>
#endif //_MSC_VER
#include <stdexcept>

#define BIN_TABLE_FORMAT_VERSION 2
#define BIN_TABLE_HEADER_LEN (7 * sizeof(uint32_t))
#define MAX_BYTES_TO_SWAP 16

template <class A> class TableBinFile2 : public TableBase2<A>
{
public:
	enum Types {
		Undefined = 0,
		Float = 1,
		Int = 2
	};

	TableBinFile2();
	virtual ~TableBinFile2();
	TableBinFile2(const TableBinFile2<A> &a);
	virtual TableBinFile2<A>& operator=(const TableBase2<A> &a);
	virtual TableBinFile2<A>& operator=(const TableBinFile2<A> &a);
	
	virtual int Open(const char *filename);
	virtual int Save();
	virtual int SaveAs(const char *filename);

	virtual int NumRows();
	virtual int NumCols();
	virtual void Clear();
	virtual int SetFileLength(streampos newLength);
	virtual int PreallocateSize(unsigned int rows, unsigned int cols);

	virtual int SetRow(unsigned int rowNum, vector<A> &row);
	virtual int SetCol(unsigned int colNum, vector<A> &col);
	virtual int GetRow(unsigned int rowNum, vector<A> &rowOut);
	virtual int GetCol(unsigned int colNum, vector<A> &colOut);
	virtual int GetVal(unsigned int rowNum, unsigned int colNum, A &out);

	fstream data;
	string filenameOpened;
	uint32_t format, rows, cols, wordSize, encoding;
	bool readOnly, dynamicallyAddRows;
	bool bigEndianFile, bigEndianLocal;
};

//************************************************************************

void WriteByteIndep(fstream *data, const char *buffer, unsigned int size, bool swap)
{
	if(!swap)
	{
		data->write(buffer, size);
		return;
	}

	if(size > MAX_BYTES_TO_SWAP)
	{
		logic_error errObj("Swapping more than MAX_BYTES_TO_SWAP bytes not implemented");
		throw(errObj);		
	}

	char temp[MAX_BYTES_TO_SWAP];
	for(unsigned int i=0;i<size;i++)
		temp[i] = buffer[size - i - 1];
	
	data->write(temp, size);	
}

void ReadByteIndep(fstream *data, char *buffer, unsigned int size, bool swap)
{
	if(!swap)
	{
		data->read(buffer, size);
		return;
	}

	if(size > MAX_BYTES_TO_SWAP)
	{
		logic_error errObj("Swapping more than MAX_BYTES_TO_SWAP bytes not implemented");
		throw(errObj);		
	}

	char temp[MAX_BYTES_TO_SWAP];
	data->read(temp, size);	

	for(unsigned int i=0;i<size;i++)
		buffer[i] = temp[size - i - 1];
}

//************************************************

template <class A> TableBinFile2<A>::TableBinFile2() : TableBase2<A> ()
{
	format = BIN_TABLE_FORMAT_VERSION;
	rows = 0;
	cols = 0;
	readOnly = 0;
	dynamicallyAddRows = 1;
	wordSize = sizeof(A);
	encoding = TableBinFile2<A>::Undefined;
	bigEndianLocal = htonl(0x01) == 0x01;
	bigEndianFile = bigEndianLocal;
}

template <class A> TableBinFile2<A>::~TableBinFile2()
{
	data.flush();
	data.close();
}

template <class A> TableBinFile2<A>::TableBinFile2(const TableBinFile2<A> &a)
{
	operator=(a);
}

template <class A>TableBinFile2<A>& TableBinFile2<A>::operator=(const TableBase2<A> &a)
{
	return *this;
}

template <class A>TableBinFile2<A>& TableBinFile2<A>::operator=(const TableBinFile2<A> &a)
{
	format = a.format;
	rows = a.rows;
	cols = a.cols;
	readOnly = a.readOnly;
	dynamicallyAddRows = a.dynamicallyAddRows;
	//data = a.data;
	wordSize = sizeof(A);
	encoding = TableBinFile2<A>::Undefined;
	bigEndianLocal = htonl(0x01) == 0x01;
	bigEndianFile = bigEndianLocal;
	Open(a.filenameOpened.c_str());

	return *this;	
}

template <class A>int TableBinFile2<A>::Open(const char *filename)
{
	//Try to open pre-existing file
	data.clear();
	data.close();
	if(!readOnly)
		data.open(filename,ios_base::in | ios_base::out | ios_base::binary);
	else
		data.open(filename,ios_base::in | ios_base::binary);
	int openFailed = data.fail();
	data.clear();

	//Try to open read only
	if(openFailed)
	{
		data.open(filename,ios_base::in | ios_base::binary);
		openFailed = data.fail();
		if(!openFailed) readOnly = 1;
	}
	data.clear();
#define BIN_FILE_TYPE_ID "v2bi"
	if(openFailed && !readOnly)
	{
		//Create a file with this name
		fstream newfile(filename,fstream::out);
		uint32_t nformat = BIN_TABLE_FORMAT_VERSION, nrows = 0, ncols = 0;
		data->write(BIN_FILE_TYPE_ID, 4);
		WriteByteIndep(&newfile, (char *)&nformat, sizeof(uint32_t), !bigEndianLocal);
		WriteByteIndep(&newfile, (char *)&nrows, sizeof(uint32_t), !bigEndianLocal);
		WriteByteIndep(&newfile, (char *)&ncols, sizeof(uint32_t), !bigEndianLocal);
		WriteByteIndep(&newfile, (char *)&wordSize, sizeof(uint32_t), !bigEndianLocal);
		WriteByteIndep(&newfile, (char *)&encoding, sizeof(uint32_t), !bigEndianLocal);
		char bigEndianTemp = bigEndianFile;
		WriteByteIndep(&newfile, (char *)&bigEndianTemp, sizeof(char), !bigEndianLocal);
		
		newfile.close();

		//Try to open the new file
		data.clear();
		data.open(filename,ios_base::in | ios_base::out | ios_base::binary);
		openFailed = data.fail();
		data.clear();
	}

	if(!data.is_open()) return -1;

	char fileTypeId[4]; const char binTableFileId = BIN_FILE_TYPE_ID;
	data->read(fileTypeId, size);	
	if(fileTypeId[0] != binTableFileId[0] 
		|| fileTypeId[1] != binTableFileId[1]
		|| fileTypeId[2] != binTableFileId[2]
		|| fileTypeId[3] != binTableFileId[3])
	{
		logic_error errObj("Not a binary table file");
		throw(errObj);	
	}

	ReadByteIndep (&data,(char *)&format, sizeof(uint32_t), !bigEndianLocal);
	if(data.fail()) {data.clear(); return -2;}
	if(format != BIN_TABLE_FORMAT_VERSION)
	{
		logic_error errObj("Unexpected file encoding (wrong version)");
		throw(errObj);			
	}
	
	ReadByteIndep (&data,(char *)&rows, sizeof(uint32_t), !bigEndianLocal);
	if(data.fail()) {data.clear(); return -2;}

	ReadByteIndep (&data,(char *)&cols, sizeof(uint32_t), !bigEndianLocal);
	if(data.fail()) {data.clear(); return -2;}

	uint32_t fileWordSize = 0;
	ReadByteIndep (&data,(char *)&fileWordSize, sizeof(uint32_t), !bigEndianLocal);
	if(data.fail()) {data.clear(); return -2;}
	if(fileWordSize != wordSize)
	{
		logic_error errObj("Unexpected word size");
		throw(errObj);			
	}

	uint32_t fileEncoding = 0;
	ReadByteIndep (&data,(char *)&fileEncoding, sizeof(uint32_t), !bigEndianLocal);
	if(data.fail()) {data.clear(); return -2;}
	if(fileEncoding != encoding)
	{
		cout << "File encoding = " << fileEncoding << ", expected " << encoding << endl;
		logic_error errObj("Unexpected variable encoding");
		throw(errObj);
	}
	//if(fileEncoding != TableBinFile2<A>::Undefined)
	//{
	//	logic_error errObj("Table encoding undefined");
	//	throw(errObj);			
	//}

	char bigEndianTemp = 0x00;
	ReadByteIndep (&data,(char *)&bigEndianTemp, sizeof(char), !bigEndianLocal);
	if(data.fail()) {data.clear(); return -2;}
	bigEndianFile = bigEndianTemp & 0x01;

	//cout << "Format ver " << format << ", Rows " << rows << ", Cols " << cols << ", wordSize " << wordSize << endl;
	//cout << "Encoding " << encoding << ", bigEndianFile " << bigEndianFile << ", bigEndianLocal " << bigEndianLocal << endl;

	//logic_error errObj(out.str());
	//throw(errObj);

	filenameOpened = filename;

	//cout << format << ", " << rows << ", " << cols << endl;
	//data.seekg (0, ios::end);
	//streampos length = data.tellg();
	//cout << length << endl;
	return 1;

}

template <class A>int TableBinFile2<A>::Save()
{
	return 0;
}

template <class A>int TableBinFile2<A>::SaveAs(const char *filename)
{
	return -1;
}

template <class A>int TableBinFile2<A>::NumRows()
{
	return rows;
}

template <class A>int TableBinFile2<A>::NumCols()
{
	return cols;
}

template <class A>void TableBinFile2<A>::Clear()
{
	rows = 0;
	cols = 0;
	format = 1;
	readOnly = 0;
}

template <class A>int TableBinFile2<A>::SetFileLength(streampos newLength)
{
	//cout << "set " << (streampos) newLength << endl;
	data.seekg (0, ios::end);
	streampos length = data.tellg();
	if(newLength <= length) return 0;

	//cout << "Write 0x00 to " << newLength << endl;
	data.seekp(newLength-(streampos)1, ios::beg);
	char temp = 0x00;
	WriteByteIndep(&data, &temp, sizeof(temp), bigEndianLocal != bigEndianFile);
	return 1;
}

template <class A>int TableBinFile2<A>::PreallocateSize(unsigned int rowsIn, unsigned int colsIn)
{
	int headerLen = BIN_TABLE_HEADER_LEN;
	streampos total = (streampos)headerLen + (streampos)rowsIn * (streampos)colsIn * (streampos)sizeof(A);
	SetFileLength(total);

	data.seekp(0, ios::beg);
	uint32_t nformat = BIN_TABLE_FORMAT_VERSION, nrows = rowsIn, ncols = colsIn;
	data->write(BIN_FILE_TYPE_ID, 4);
	WriteByteIndep(&data, (char *)&nformat, sizeof(uint32_t), !bigEndianLocal);
	WriteByteIndep(&data, (char *)&nrows, sizeof(uint32_t), !bigEndianLocal);
	WriteByteIndep(&data, (char *)&ncols, sizeof(uint32_t), !bigEndianLocal);
	WriteByteIndep(&data, (char *)&wordSize, sizeof(uint32_t), !bigEndianLocal);
	WriteByteIndep(&data, (char *)&encoding, sizeof(uint32_t), !bigEndianLocal);
	char bigEndianTemp = bigEndianFile;
	WriteByteIndep(&data, (char *)&bigEndianTemp, sizeof(char), !bigEndianLocal);

	cols = colsIn;
	rows = rowsIn;
	return 1;
}

template <class A>int TableBinFile2<A>::SetRow(unsigned int rowNum, vector<A> &row)
{
	if(readOnly) return -1;
	if(dynamicallyAddRows && rowNum >= rows)
	{
		//cout << "Resizing for row " << rowNum << " (" << cols << ")" << endl;
		PreallocateSize(rowNum + 1, this->cols);
	}

	int headerLen = BIN_TABLE_HEADER_LEN;
	streampos startOffset = (streampos)rowNum * (streampos)cols * (streampos)sizeof(A) + (streampos)headerLen;
	data.seekp(startOffset, ios::beg);

	for(unsigned int i=0;i<row.size();i++)
	{
		if(i >= cols) {return -1;} //Prevent overflow
		WriteByteIndep(&data,(char *)&row[i], sizeof(A), bigEndianLocal != bigEndianFile);
	}
	//cout << "Setting row " << rowNum << " at offset " << startOffset << " to " << startOffset + row.size() << endl;

	return 1;
}

template <class A>int TableBinFile2<A>::SetCol(unsigned int colNum, vector<A> &col)
{
	if(readOnly) return -1;
	if(dynamicallyAddRows && col.size() > rows)
	{
		PreallocateSize(col.size(), this->cols);
	}

	int headerLen = BIN_TABLE_HEADER_LEN;
	for(unsigned int i=0;i<col.size();i++)
	{
		if(i >= rows) {return -1;} //Prevent overflow

		streampos offset = (streampos)i * (streampos)cols * (streampos)sizeof(A) + (streampos)colNum * (streampos)sizeof(A) + (streampos)headerLen;
		data.seekp(offset, ios::beg);
		WriteByteIndep(&data, (char *)&col[i], sizeof(A), bigEndianLocal != bigEndianFile);
	}
	return 1;
}

template <class A>int TableBinFile2<A>::GetRow(unsigned int rowNum, vector<A> &rowOut)
{
	rowOut.clear();
	if(rowNum >= rows) return -1;

	int headerLen = BIN_TABLE_HEADER_LEN;
	streampos startOffset = (streampos)rowNum * (streampos)cols * (streampos)sizeof(A) + (streampos)headerLen;
	data.seekg(startOffset, ios::beg);

	for(unsigned int i=0;i<cols;i++)
	{
		A temp;
		ReadByteIndep(&data, (char *)&temp, sizeof(A), bigEndianLocal != bigEndianFile);
		rowOut.push_back(temp);
	}
	return 1;
}

template <class A>int TableBinFile2<A>::GetCol(unsigned int colNum, vector<A> &colOut)
{
	colOut.clear();
	if(colNum >= cols) return -1;

	int headerLen = BIN_TABLE_HEADER_LEN;
	for(unsigned int i=0;i<rows;i++)
	{
		A temp;
		streampos offset = (streampos)i * (streampos)cols * (streampos)sizeof(A) 
			+ (streampos)colNum * (streampos)sizeof(A) + (streampos)headerLen;
		data.seekg(offset, ios::beg);
		ReadByteIndep(&data, (char *)&temp, sizeof(A), bigEndianLocal != bigEndianFile);
		colOut.push_back(temp);
	}
	return 1;
}

template <class A>int TableBinFile2<A>::GetVal(unsigned int rowNum, unsigned int colNum, A &out)
{
	if(colNum >= cols) return -1;
	if(rowNum >= rows) return -2;
	
	int headerLen = BIN_TABLE_HEADER_LEN;
	streampos offset = (streampos)rowNum * (streampos)cols * (streampos)sizeof(A) 
		+ (streampos)colNum * (streampos)sizeof(A) + (streampos)headerLen;
	data.seekg(offset, ios::beg);
	ReadByteIndep(&data,(char *)&out, sizeof(A),bigEndianLocal != bigEndianFile);
	
	return 1;
}

//******************************************

#endif //TABLE_BIN_FILE2_H


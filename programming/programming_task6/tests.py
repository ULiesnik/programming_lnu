import unittest

import functions as f
import validation as v
import transaction as t
import collection as c
import menu as m
import memento
from datetime import date
import json

class Test_collection(unittest.TestCase):
    def setUp(self):
        self.collect=c.Collection()
        self.collect.read_from_file("TestFile.txt")

    def tearDown(self):
        self.collect=c.Collection()
        self.collect.read_from_file("TestFile.txt")
        self.collect.write_to_file("TestFile2.txt")
        
    def test_file_reading1(self):
        self.assertNotEqual(len(self.collect.array),0,"Collection is empty")

    def test_file_reading2(self):
        self.assertEqual(len(self.collect.array),14,"Not all transaction readed")

    def test_file_writing1(self):
        self.collect=c.Collection()
        self.collect.write_to_file("TestFile2.txt")
        self.assertEqual(len(self.collect.array),0)
        with open("TestFile2.txt") as F:
            lines=F.readlines()
        self.assertEqual(len(lines),0)
        self.collect.read_from_file("TestFile.txt")
        self.collect.write_to_file("TestFile2.txt")
        with open("TestFile2.txt") as F:
            lines=F.readlines()
        self.assertEqual(len(lines),14,"Not all transaction written")
    
    def test_adding(self):
        print("Testing adding function:")
        self.collect.add_member_to_file("TestFile2.txt")
        with open("TestFile2.txt") as F:
            lines=F.readlines()
        line=self.collect.array[14].data_as_str_line()+'\n'
        self.assertEqual(len(self.collect.array),15,"Not added")
        self.assertIn(line,lines,"Not added to file")
    

    def test_editing(self):
        identificator="8778933335"
        expected=self.collect.array[8]
        previous_line=expected.data_as_str_line()+'\n'
        print("Testing editing function:")
        self.collect.edit_in_file("TestFile2.txt",identificator)
        with open("TestFile2.txt") as F:
            lines=F.readlines()
        line=self.collect.array[13].data_as_str_line()+'\n'
        self.assertNotIn(previous_line,lines,"Not delited")
        self.assertIn(line,lines,"Not added to file")
    
    def test_sorting1(self):
        self.collect.sort("payer_name")
        self.assertEqual(self.collect.array[0].__dict__["payer_name"],"Anna","Sorting by name does not work")
      
    def test_sorting2(self):
        self.collect.sort("id")
        self.assertEqual(self.collect.array[0].__dict__["cvc"],"3647","Sorting by id does not work")

    def test_sorting3(self):
        self.collect.sort("card_number")
        self.assertEqual(self.collect.array[0].__dict__["payer_name"],"Anna","Sorting by card does not work")
    
    def test_sorting4(self):
        self.collect.sort("date")
        self.assertEqual(self.collect.array[0].__dict__["id"],"5454695370","Sorting by date does not work")

    def test_sorting5(self):
        self.collect.sort("amount")
        self.assertEqual(self.collect.array[0].__dict__["card_number"],"2345567890345345","Sorting by int type value does not work")

    def test_removing1(self):
        self.collect.remove_member("Lily")
        self.assertEqual(len(self.collect.array),13,"Removing does not work")

    def test_removing2(self):
        expected=self.collect.array[10]
        self.collect.remove_member("2025")
        self.assertNotIn(expected,self.collect.array,"Removing does not work")

    def test_removing_from_file1(self):
        T=self.collect.array[7]
        expected=T.data_as_str_line()
        self.collect.remove_from_file("TestFile2.txt","Colin")
        with open("TestFile2.txt") as F:
            lines=F.readlines()
        self.assertNotIn(expected,lines,"Transaction data is still in file")

    def test_removing_from_file2(self):
        self.collect.remove_member("3457357495746401")
        self.assertEqual(len(self.collect.array),13,"Removing does not work")

    def test_searching1(self):
        found,pos=self.collect.is_found("Roger")
        self.assertTrue(found,"Haven`t found transaction")
        self.assertEqual(pos,3,"Returns not proper position")

    def test_searching2(self):
        found,pos=self.collect.is_found("7878673450")
        self.assertTrue(found,"Haven`t found transaction")
        self.assertEqual(self.collect.array[pos].__dict__["payer_name"],"Mary","Searching doesn`t work")

    def test_searching3(self):
        found,pos=self.collect.is_found("4567808")
        self.assertTrue(found,"Haven`t found transaction")
        self.assertEqual(self.collect.array[pos].__dict__["id"],"4567808753","Searching by partial match doesn`t work")
    
    def test_copy(self):
        new_collect=self.collect.copy()
        self.assertListEqual(self.collect.array,new_collect.array,"Not proper copy")

    def test_memento_adding(self):
        ordinator=memento.Ordinator(self.collect.copy())
        _mementos=memento.Caretaker(ordinator)
        _mementos.add()
        self.assertListEqual(_mementos.mementos[0].state.array,self.collect.array,"Not added prorerly")

    def test_undo_and_redo(self):
        expected=self.collect.copy()
        ordinator=memento.Ordinator(self.collect.copy())
        _mementos=memento.Caretaker(ordinator)
        _mementos.add()
        self.collect.sort("id")
        ordinator.set_state(self.collect.copy())
        _mementos.undo()
        self.assertListEqual(ordinator.state.array,expected.array,"Rollingback to previous state failed")
        self.assertEqual(_mementos.undo_history[0].state.array[0].__dict__['id'],"0004567303","Adding previous state to undo_history failed")
        _mementos.redo()
        self.assertEqual(len(_mementos.undo_history),0)
        self.assertNotEqual(ordinator.state.array[0].__dict__['id'],"9999123456","Rollingback to last state failed")

if __name__ == '__main__':
    unittest.main()


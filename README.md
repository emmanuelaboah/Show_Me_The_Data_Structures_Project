# Data structures in Python

Six exercises from the Udacity Data Structures and Algorithms Nanodegree. Each explores how the choice of representation affects a concrete operation.

| Exercise | Design question |
| --- | --- |
| [LRU cache](LRU%20Cache/) | Which key should be evicted next? |
| [File recursion](File%20Recursion/) | How do we traverse nested directories? |
| [Huffman coding](Huffman%20Coding/) | How can frequent symbols use fewer bits? |
| [Group membership](Active%20Directory/) | How do we search every branch without revisiting groups? |
| [Blockchain](Blockchain/) | How are successive records linked? |
| [Union and intersection](Union%20and%20Intersection/) | How do two linked lists share values? |

## Run the checks

Run these scripts from the repository root with Python 3. Each uses the standard library.

```sh
python "Active Directory/Active directory.py"
python "LRU Cache/LRU Cache.py"
python "Union and Intersection/Union and intersection.py"
```

The [membership search](Active%20Directory/Active%20directory.py) checks sibling groups and cycles. The cache checks which key survives a read or update. The linked-list checks confirm that duplicates collapse and the input lists remain unchanged.

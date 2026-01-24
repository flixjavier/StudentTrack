What does sqlite3.connect() do?
This command create the connection between the database file. If there is no database file. Will create one. 

Why do we create a cursor?

cursors is an object that allow us to make an interaction with the database and allow us to create commands and fetch the queries. meaning that is like a box that goes from the commands and to the database. 

Why do we close the connection?
Resource management. Every connection consumes system resources. 
Control. To finish every single ransaction between the database and the commands. 
There are other reasons like portability, realibility. But i belive that first ones are important. 


TEXT NOT NULL: The main purpose is to ensure that critical fields contain valid and complete data. If a column must always have a value (e.g., a user's name, an email address, a product description), NOT NULL prevents records from being incomplete.

FOREIGN KEYS: When you want to use a primary key from another table you need to call that as a FOREIGN key and make the reference from where you are taking that info. They enforce referential integrity, ensuring relationships between tables remain valid

.commint() when you need to save something. Saves structural or data changes permanently to the database.

CURRENT_DATE VS DATE: we are using current date because i want to print the date when was created. I will not perform more with this. CURRENT_DATE auto-generates the date at insertion time, while DATE defines the column type.

SQLite viewer helps me to check the database.

Why each table exists? 
Each table contains different information, in order to kept the information organize and accesible with out duplication, each table only store specific data. 

Why grades has foreign keys?
Grades has foreign keys because it would crossreference the information of the grades and be assigned to specifict students. If we do not use foreign keys the grades would not have students assigned. 

What AUTOINCREMENT does?
because we need the ID to be uniques, It would increment the number of all IDs when create them. In this way we will not have 2 same IDs. 

Why submitted_at is a DATETIME?
stores date and time. We use DATETIME when you need to store a specific point in time (e.g., a transaction timestamp, an event log entry)

INSERT INTO: this command helps to insert information into the table, following an specific patter. 

Why is it important that students and courses are inserted before grades?
because if the are no student the foreign key would not exist so there are nothing related to that. 

What would happen if you tried to insert a grade with student_id = 99 right now?
There is not student_id 99, so it would give you an error. That student does not exist. But if you do not have foreign key enforce anable, it would add the information to the database. So is important to enforce the foreign key. 

Why do you think SQLite does NOT enforce foreign keys by default?

enforcying foreing keys means the database management system automatically maintains referential integrity between related tables. you can not insert invalit information. you cannot insert a row into a "child" table if its foreign key value does not correspond to an existing value in the "parent" table's primary key. 
SQlite do not enforce foreign keys mostly because of backward compatibility with older versions of the software that did not support them. 


Why is using ? placeholders safer than string formatting SQL?
The information that would replace the placeholder is used as data only, not like SQL commands. So is necessary for security reasons. You can not inject malicius commands as data. 

Why is committing inside each menu option better than committing once at the end?

because if the software crash in any step, you could lose your information, and noting will be committing. 

What would happen if the program crashed before connection.commit()?
Well all the information, or transactions will be treated as incomplete. 
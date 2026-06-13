CREATE DATABASE IF NOT EXISTS STUDENT_MANAGEMENT_SYSTEM;
USE STUDENT_MANAGEMENT_SYSTEM;
 show tables;
DROP TABLE IF EXISTS GRADES;
DROP TABLE IF EXISTS STUDENT_DETAILS;

CREATE TABLE STUDENT_DETAILS (
    ADMISSION_NUMBER INT PRIMARY KEY,
    NAME VARCHAR(100),
    GENDER VARCHAR(2),
    PHONE_NUMBER VARCHAR(10), 
    EMAIL VARCHAR(100),
    STREAM VARCHAR(50),
    MARKS INT
); 

INSERT INTO STUDENT_DETAILS (ADMISSION_NUMBER, NAME, GENDER, PHONE_NUMBER, EMAIL, STREAM, MARKS) VALUES
(4521, 'John Doe', 'M', '876543210', 'johndoe@example.com', 'Science', 510),
(9832, 'Emma Watson', 'F', '123456789', 'emmawatson@example.com', 'Commerce', 552),
(5723, 'Liam Smith', 'M', '234567890', 'liamsmith@example.com', 'Humanities', 468),
(2308, 'Sophia Turner', 'F', '345678901', 'sophiaturner@example.com', 'Science', 528),
(6901, 'Noah Johnson', 'M', '456789012', 'noahjohnson@example.com', 'Science', 495),
(3145, 'Ava Brown', 'F', '567890123', 'avabrown@example.com', 'Commerce', 540),
(8276, 'Mia Davis', 'F', '678901234', 'miadavis@example.com', 'Humanities', 475),
(5093, 'William Lee', 'M', '789012345', 'williamlee@example.com', 'Science', 515),
(6781, 'Isabella Wilson', 'F', '890123456', 'isabellawilson@example.com', 'Commerce', 560),
(3924, 'James Taylor', 'M', '901234567', 'jamestaylor@example.com', 'Humanities', 430);

SELECT * FROM STUDENT_DETAILS;

CREATE TABLE GRADES (
    ADMISSION_NUMBER INT,
    SUBJECT VARCHAR(50),
    TERM_1_EXAM FLOAT,
    TERM_2_EXAM FLOAT,
    FINAL_TERM FLOAT,
    TOTAL_AVG FLOAT,
    FOREIGN KEY (ADMISSION_NUMBER) REFERENCES STUDENT_DETAILS(ADMISSION_NUMBER)
); 
INSERT INTO GRADES (ADMISSION_NUMBER, SUBJECT, TERM_1_EXAM, TERM_2_EXAM, FINAL_TERM, TOTAL_AVG) VALUES
(4521, 'Physics', 85.5, 78.0, 90.0, 84.5),
(4521, 'Chemistry', 88.0, 80.5, 91.0, 86.5),
(4521, 'Mathematics', 90.0, 82.5, 94.0, 88.8),
(9832, 'Economics', 72.0, 78.5, 85.0, 78.5),
(9832, 'Accountancy', 75.5, 80.0, 86.5, 80.7),
(9832, 'Business Studies', 78.0, 82.5, 88.0, 82.8),
(5723, 'History', 70.0, 65.0, 72.0, 69.0),
(5723, 'Geography', 73.5, 68.0, 75.0, 72.2),
(5723, 'Political Science', 75.0, 72.0, 78.0, 75.0),
(2308, 'Physics', 85.0, 88.0, 91.0, 88.0),
(2308, 'Chemistry', 87.0, 85.0, 89.0, 87.0),
(2308, 'Mathematics', 89.5, 86.0, 92.5, 89.3),
(6901, 'Physics', 80.0, 75.5, 80.0, 78.5),
(6901, 'Chemistry', 82.0, 77.0, 84.0, 81.0),
(6901, 'Mathematics', 85.0, 80.0, 88.0, 84.3),
(3145, 'Economics', 80.0, 76.5, 83.0, 79.8),
(3145, 'Accountancy', 83.5, 78.0, 86.0, 82.5),
(3145, 'Business Studies', 85.0, 79.0, 87.5, 83.8),
(8276, 'History', 68.0, 72.5, 70.0, 70.2),
(8276, 'Geography', 71.0, 74.0, 75.5, 73.5),
(8276, 'Political Science', 73.5, 75.0, 78.0, 75.5),
(5093, 'Physics', 90.0, 85.0, 93.5, 89.5),
(5093, 'Chemistry', 92.0, 87.5, 95.0, 91.5),
(5093, 'Mathematics', 94.0, 88.0, 96.0, 92.7),
(6781, 'Economics', 76.0, 80.5, 84.0, 80.2),
(6781, 'Accountancy', 78.0, 82.0, 85.0, 81.0),
(6781, 'Business Studies', 80.0, 83.5, 87.0, 83.5),
(3924, 'History', 65.0, 70.0, 68.0, 67.6),
(3924, 'Geography', 67.5, 71.0, 69.5, 69.3),
(3924, 'Political Science', 69.0, 72.0, 70.0, 70.7);

SELECT * FROM GRADES;

create table health(
    ADMISSION_NUMBER INT,
    HEIGHT float,
    WEIGHT float,
    BLOOD_TYPE varchar(5),
    FOREIGN KEY (ADMISSION_NUMBER) REFERENCES STUDENT_DETAILS(ADMISSION_NUMBER));
-- Insert sample data into the HEALTH table
INSERT INTO HEALTH (ADMISSION_NUMBER, HEIGHT, WEIGHT, BLOOD_TYPE) VALUES
(4521, 5.9, 70.5, 'O+'),
(9832, 5.5, 58.0, 'A+'),
(5723, 5.7, 65.0, 'B+'),
(2308, 5.8, 62.5, 'AB+'),
(6901, 6.0, 74.0, 'O-'),
(3145, 5.6, 59.5, 'A-'),
(8276, 5.4, 54.5, 'B-'),
(5093, 6.1, 80.0, 'O+'),
(6781, 5.8, 68.0, 'AB-'),
(3924, 5.7, 63.0, 'A+');
SELECT * FROM HEALTH;


CREATE TABLE FEE_DETAILS (
    ADMISSION_NUMBER INT,
    TOTAL_FEE FLOAT,
    PAID_AMOUNT FLOAT,
    DUE_DATE DATE,
    FOREIGN KEY (ADMISSION_NUMBER) REFERENCES STUDENT_DETAILS(ADMISSION_NUMBER)
);
INSERT INTO FEE_DETAILS VALUES
(4521, 50000, 50000, NULL), 
(9832, 45000, 40000, '2024-12-01'), 
(5723, 40000, 40000, NULL), 
(2308, 48000, 46000, '2024-11-30'),
(6901, 50000, 50000, NULL),
(3145, 45000, 44000, '2024-11-28'), 
(8276, 40000, 40000, NULL), 
(5093, 52000, 50000, '2024-12-05'), 
(6781, 46000, 46000, NULL),
(3924, 42000, 41000, '2024-11-25'); 
SELECT * FROM FEE_DETAILS;


CREATE TABLE ACTIVITIES (
    ADMISSION_NUMBER INT,
    ACTIVITY_NAME VARCHAR(100),
    PARTICIPATION_DATE DATE,
    ACHIEVEMENT VARCHAR(200),
    FOREIGN KEY (ADMISSION_NUMBER) REFERENCES STUDENT_DETAILS(ADMISSION_NUMBER)
);
INSERT INTO ACTIVITIES VALUES
(4521, 'Basketball Tournament', '2024-08-15', 'Winner'),
(9832, 'Debate Competition', '2024-09-10', 'Runner-Up'),
(5723, 'Art Exhibition', '2024-07-20', 'Participant'),
(2308, 'Science Fair', '2024-10-05', 'Best Project'),
(6901, 'Music Concert', '2024-06-12', 'Performer'),
(3145, 'Drama Club Play', '2024-05-25', 'Lead Role'),
(8276, 'Sports Meet', '2024-04-18', 'Gold in 100m Sprint'),
(5093, 'Coding Hackathon', '2024-03-22', '2nd Place'),
(6781, 'Environment Drive', '2024-01-30', 'Organizer'),
(3924, 'Photography Contest', '2024-02-14', 'Best Portrait');


CREATE TABLE LIBRARY (
    BOOK_ID INT PRIMARY KEY,
    BOOK_NAME VARCHAR(100),
    ISSUED_TO INT,
    ISSUE_DATE DATE,
    RETURN_DATE DATE,
    FOREIGN KEY (ISSUED_TO)
        REFERENCES STUDENT_DETAILS (ADMISSION_NUMBER)
);
INSERT INTO LIBRARY VALUES
(101, 'Introduction to Physics', 4521, '2024-10-01', '2024-10-15'),
(102, 'Principles of Economics', 9832, '2024-09-20', '2024-10-05'),
(103, 'World History: Modern Era', 5723, '2024-08-25', NULL), -- Not yet returned
(104, 'Advanced Chemistry', 2308, '2024-11-01', '2024-11-15'),
(105, 'Programming in Python', 5093, '2024-07-10', NULL), -- Not yet returned
(106, 'Art of Debate', 9832, '2024-06-15', '2024-06-30'),
(107, 'Astronomy for Beginners', 6901, '2024-05-18', '2024-06-01'),
(108, 'Business Studies Essentials', 3145, '2024-10-25', NULL), -- Not yet returned
(109, 'Environmental Science', 8276, '2024-09-01', '2024-09-20'),
(110, 'Modern Photography Techniques', 3924, '2024-08-10', '2024-08-25');

   select * from LIBRARY; 
ALTER TABLE Library CHANGE ISSUED_TO ADMISSION_NUMBER INT;

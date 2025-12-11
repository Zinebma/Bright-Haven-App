CREATE DATABASE brighthaven_db;
USE brighthaven_db;

CREATE TABLE bh_diary(
	log_id INT AUTO_INCREMENT PRIMARY KEY,
    log_date DATE DEFAULT (CURRENT_DATE),
    log_title VARCHAR(100) DEFAULT 'Untitled',
    log_text VARCHAR(500) NOT NULL
);

-- SELECT * FROM bh_diary;
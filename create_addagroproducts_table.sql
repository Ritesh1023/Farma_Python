-- Create addagroproducts table with image column
-- Use this for fresh installation or to recreate the table

-- WARNING: This will delete existing data!
-- Backup first if you have existing products

DROP TABLE IF EXISTS `addagroproducts`;

CREATE TABLE `addagroproducts` (
  `pid` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `email` varchar(50) NOT NULL,
  `productname` varchar(100) NOT NULL,
  `productdesc` varchar(300) NOT NULL,
  `price` int(100) NOT NULL,
  `image` varchar(200) DEFAULT 'default.jpg',
  PRIMARY KEY (`pid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=1;

-- Verify table was created
DESCRIBE addagroproducts;

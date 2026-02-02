-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jan 19, 2026 at 05:56 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `db_transaksirawatinap_zhavira`
--

-- --------------------------------------------------------

--
-- Table structure for table `tb_kamar_zhavira`
--

CREATE TABLE `tb_kamar_zhavira` (
  `id_kamar_zhavira` varchar(50) NOT NULL,
  `no_kamar_zhavira` int(100) NOT NULL,
  `kelas_zhavira` varchar(5) NOT NULL,
  `status_kamar_zhavira` enum('Terisi','Tersedia') NOT NULL,
  `harga_zhavira` int(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tb_kamar_zhavira`
--

INSERT INTO `tb_kamar_zhavira` (`id_kamar_zhavira`, `no_kamar_zhavira`, `kelas_zhavira`, `status_kamar_zhavira`, `harga_zhavira`) VALUES
('K001', 100, 'A', 'Terisi', 2000000),
('K002', 101, 'B', 'Tersedia', 1500000),
('K003', 102, 'C', 'Tersedia', 1000000),
('K004', 104, 'D', 'Terisi', 500000),
('K005', 105, 'E', 'Tersedia', 250000);

-- --------------------------------------------------------

--
-- Table structure for table `tb_pasien_zhavira`
--

CREATE TABLE `tb_pasien_zhavira` (
  `id_pasien_zhavira` varchar(50) NOT NULL,
  `nama_zhavira` varchar(100) NOT NULL,
  `alamat_zhavira` text NOT NULL,
  `kontak_zhavira` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tb_pasien_zhavira`
--

INSERT INTO `tb_pasien_zhavira` (`id_pasien_zhavira`, `nama_zhavira`, `alamat_zhavira`, `kontak_zhavira`) VALUES
('PS001', 'Rani Ratnasari', 'Jl. Cibabat No.12', '0892369851475'),
('PS002', 'Muhammad Rahmat', 'Jl. Cibeber No167', '0856321479510'),
('PS003', 'Indah Permata', 'Jl. Kolmas No10', '0823654179025'),
('PS004', 'Aisyah Zahra', 'Jl. Pesantren No.15', '0812365478965'),
('PS005', 'Aqlan Harith', 'Jl. Jati No23', '0863214597805');

-- --------------------------------------------------------

--
-- Table structure for table `tb_rawat_inap_zhavira`
--

CREATE TABLE `tb_rawat_inap_zhavira` (
  `id_rawat_zhavira` varchar(50) NOT NULL,
  `id_pasien_zhavira` varchar(50) NOT NULL,
  `id_kamar_zhavira` varchar(50) NOT NULL,
  `tgl_masuk_zhavira` date NOT NULL,
  `tgl_keluar_zhavira` date NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tb_rawat_inap_zhavira`
--

INSERT INTO `tb_rawat_inap_zhavira` (`id_rawat_zhavira`, `id_pasien_zhavira`, `id_kamar_zhavira`, `tgl_masuk_zhavira`, `tgl_keluar_zhavira`) VALUES
('RI001', 'PS001', 'K001', '2026-01-02', '2026-01-04'),
('RI002', 'PS002', 'K002', '2026-01-03', '2026-01-05'),
('RI003', 'PS003', 'K003', '2025-12-23', '2025-12-26'),
('RI004', 'PS004', 'K004', '2025-12-01', '2025-12-07'),
('RI005', 'PS005', 'K005', '2025-11-27', '2025-11-30');

-- --------------------------------------------------------

--
-- Table structure for table `tb_transaksi_zhavira`
--

CREATE TABLE `tb_transaksi_zhavira` (
  `id_transaksi_zhavira` varchar(50) NOT NULL,
  `id_rawat_zhavira` varchar(50) NOT NULL,
  `id_pasien_zhavira` varchar(50) NOT NULL,
  `nama_pasien_zhavira` varchar(100) NOT NULL,
  `id_kamar_zhavira` varchar(10) NOT NULL,
  `harga_zhavira` int(255) NOT NULL,
  `tgl_masuk_zhavira` date NOT NULL,
  `tgl_keluar_zhavira` date NOT NULL,
  `total_biaya_zhavira` int(255) NOT NULL,
  `status_pembayaran_zhavira` enum('Terbayar','Belum Terbayar') NOT NULL,
  `tgl_zhavira` date NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tb_transaksi_zhavira`
--

INSERT INTO `tb_transaksi_zhavira` (`id_transaksi_zhavira`, `id_rawat_zhavira`, `id_pasien_zhavira`, `nama_pasien_zhavira`, `id_kamar_zhavira`, `harga_zhavira`, `tgl_masuk_zhavira`, `tgl_keluar_zhavira`, `total_biaya_zhavira`, `status_pembayaran_zhavira`, `tgl_zhavira`) VALUES
('TX01', 'RI001', 'PS001', 'Rani Ratnasari', 'K001', 2000000, '2026-01-02', '2026-01-04', 6000000, 'Terbayar', '2026-01-04'),
('TX02', 'RI002', 'PS002', 'Muhammad Rahmat', 'K002', 1500000, '2026-01-03', '2026-01-05', 4500000, 'Terbayar', '2026-01-05'),
('TX03', 'RI003', 'PS003', 'Indah Permata', 'K003', 1000000, '2025-12-23', '2025-12-26', 4000000, 'Terbayar', '2025-12-26'),
('TX04', 'RI004', 'PS004', 'Aisyah Zahra', 'K004', 500000, '2025-12-01', '2025-12-07', 3500000, 'Belum Terbayar', '2025-12-01'),
('TX05', 'RI005', 'PS005', 'Aqlan Harith', 'K005', 250000, '2025-11-27', '2025-11-30', 1000000, 'Belum Terbayar', '2025-11-27'),
('TX06', 'RI006', 'PS006', 'Rara Vier ', 'K001', 2000000, '2026-01-17', '2026-01-19', 6000000, 'Terbayar', '2026-01-19');

-- --------------------------------------------------------

--
-- Table structure for table `tb_user_zhavira`
--

CREATE TABLE `tb_user_zhavira` (
  `id_user_zhavira` varchar(50) NOT NULL,
  `username_zhavira` varchar(50) NOT NULL,
  `password_zhavira` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tb_user_zhavira`
--

INSERT INTO `tb_user_zhavira` (`id_user_zhavira`, `username_zhavira`, `password_zhavira`) VALUES
('U001', 'admin_zaza182', 'adminzaza123'),
('U002', 'resepsionis_vira172', 'resepsionisvira123'),
('U003', 'zhavira170209', 'zhavira1702'),
('U004', 'nindya020207', 'nindya0202'),
('U005', 'pertiwi070105', 'pertiwi0701');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `tb_kamar_zhavira`
--
ALTER TABLE `tb_kamar_zhavira`
  ADD PRIMARY KEY (`id_kamar_zhavira`);

--
-- Indexes for table `tb_pasien_zhavira`
--
ALTER TABLE `tb_pasien_zhavira`
  ADD PRIMARY KEY (`id_pasien_zhavira`);

--
-- Indexes for table `tb_rawat_inap_zhavira`
--
ALTER TABLE `tb_rawat_inap_zhavira`
  ADD PRIMARY KEY (`id_rawat_zhavira`,`id_pasien_zhavira`,`id_kamar_zhavira`),
  ADD KEY `id_pasien_zhavira` (`id_pasien_zhavira`,`id_kamar_zhavira`);

--
-- Indexes for table `tb_transaksi_zhavira`
--
ALTER TABLE `tb_transaksi_zhavira`
  ADD PRIMARY KEY (`id_transaksi_zhavira`,`id_rawat_zhavira`,`id_pasien_zhavira`,`id_kamar_zhavira`),
  ADD KEY `id_rawat_zhavira` (`id_rawat_zhavira`,`id_pasien_zhavira`,`id_kamar_zhavira`);

--
-- Indexes for table `tb_user_zhavira`
--
ALTER TABLE `tb_user_zhavira`
  ADD PRIMARY KEY (`id_user_zhavira`);

--
-- Constraints for dumped tables
--

--
-- Constraints for table `tb_rawat_inap_zhavira`
--
ALTER TABLE `tb_rawat_inap_zhavira`
  ADD CONSTRAINT `tb_rawat_inap_zhavira_ibfk_1` FOREIGN KEY (`id_pasien_zhavira`) REFERENCES `tb_pasien_zhavira` (`id_pasien_zhavira`),
  ADD CONSTRAINT `tb_rawat_inap_zhavira_ibfk_2` FOREIGN KEY (`id_kamar_zhavira`) REFERENCES `tb_kamar_zhavira` (`id_kamar_zhavira`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

---
title: Glossary
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "168-172"
printedPages: "151-155"
section: Glossary
pageCoverage: "168-172 full"
flags:
  - "PDF 168 is the Glossary opener (drop-cap G + teal Glossary). Live H1 is Glossary. No printed 151 on 168; 169-172 print 152-155. TOC Glossary 151 is this restart, not Ch4 PDF 162."
  - "Chapter 4 ended on 167. No Support leftover on 168."
  - "dump_table_grid on 168-172 found no boxed table (header/footer rules only). One hanging name|meaning headerless Markdown table for the whole glossary."
  - "pdfimages empty on 168-172. No cropped SVG."
  - "Wrapped term names joined with a space (Archive memory, Assembly language, Calculator serial number, Compiled language, Garbage collection, TI.GRAPH LINK™, Group certificate, High-level language, Interpreted language, Low-level language, Machine language, Operating System (OS), Program ID number, Program license, Run (Busy) Indicator, Signed application, Software owner's account, User Data Archive, Unique owner ID, Unit certificate, TI-BASIC)."
  - "Binary 0-7 decimal list is one meaning cell with br and backticks on the bit strings. Not a second Markdown table."
  - "Shareware continues 171-172 as one row. Three PDF paragraphs in that cell use br br."
  - "Symbol font U+F8EE (11) shipped as ™; U+F8E7 (7) shipped as em dash U+2014 to match Helvetica em dashes on Bit and TASM. pdftoppm had no Symbol font (blank on the PNG)."
  - "Body TI−83 Plus / TI−BASIC uses Symbol U+2212; shipped as hyphen TI-83 Plus / TI-BASIC (accepted-page convention)."
  - "Glossary term TI.GRAPH LINK™ uses a Symbol-font period U+002E between TI and GRAPH (layout TI.GRAPH). Definition Flash-D uses hyphen TI-GRAPH LINK™. Both kept as extracted."
  - "PDF 169 footer is Third Release May 14, 2002 (not May 28). Still a footer; stripped."
  - "Extra Distiller spaces after TI-83 Plus and double spaces after periods collapsed. Signed application An + font-12 gap joined. Immediate the value in B Distiller bold-space joined as in **B**."
  - "Interpreted language real- hyphen at wrap joined as real-time."
  - "Encarta ‘97 citation kept (left single quote U+2018)."
  - "Acronym expansions keep bold first letters from XML (APD, API, ASAP, ASCII, IDE)."
  - "See Chapter 3 left as printed."
  - "settings.md progress / page-coverage were not updated (explicit instruction)."
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet."
inTextPageRefs:
  - "See Chapter 3 for advantages and disadvantages."
possibleTypos:
  - "ASCII stands for."
  - "MacIntosh resident link software"
  - "without any cost of obligation"
  - "Larger numbers can be used in registered pairs"
  - "encoding characters, numerals in a seven or eight-bit binary number"
  - "drives LCD display device"
---

# Glossary

|-|-|
| **ACC** | ACC stands for accumulator. |
| **Address** | A number given to a location in memory. You can access the location by using that number, like accessing a variable by using its name. |
| **APD™** | **A**utomatic **P**ower **D**own™. |
| **API** | **A**pplication **P**rogrammer’s **I**nterface—the set of software services available to an application and the interface for using them. |
| **Applet** | A stand-alone application, usually in Flash ROM, with the associated security mechanisms in place. See ASAP. |
| **Archive memory** | Part of Flash ROM. You can store data, programs, or other variables to the user data archive, which cannot be edited or deleted inadvertently. |
| **ASAP** | **As**sembly **A**pplication **P**rogram—a RAM-resident application. |
| **ASCII** | **A**merican **S**tandard **C**ode for **I**nformation **I**nterchange—a convention for encoding characters, numerals in a seven or eight-bit binary number. ASCII stands for. |
| **Assembler** | A program that converts source code into machine language that the processor can understand, similar to compilers used with high-level languages. |
| **Assembly language** | A low-level language used to program microprocessors directly. Z80 assembly language can be used on the TI-83 Plus to write programs that execute faster than programs written in TI-BASIC. See Chapter 3 for advantages and disadvantages. |
| **Binary** | A system of counting using 0’s and 1’s. The first seven digits and the decimal equivalents are:<br>`0` 0<br>`1` 1<br>`10` 2<br>`11` 3<br>`100` 4<br>`101` 5<br>`110` 6<br>`111` 7<br>See also Hexadecimal. |
| **Bit** | Short for binary digit — either 1 or 0. In computer processing and storage, a bit is the smallest unit of information handled by a computer and is represented physically by an element such as a single pulse sent through a circuit or a small spot on a magnetic disk capable of storing either a 1 or a 0. Considered singly, bits convey little information a human would consider meaningful. In groups of eight, however, bits become the familiar bytes used to represent all types of information, including the letters of the alphabet and the digits 0 through 9. (Microsoft Encarta ‘97) |
| **Boot (code)** | A small amount of software that resides in ROM; therefore, it cannot be overwritten or erased. Boot code is required for the calculator to manage the installation of new base code. |
| **Byte** | A unit of information consisting of 8 bits, the equivalent of a single character, such as a letter. 8 bits equal {0-255} and there are 256 letters in the extended ASCII character set. Standard ASCII uses a 7-bit value (0-127), thus there are 128 characters. |
| **Calculator serial number** | An electronic serial number that resides in a calculator’s Flash memory. It is used to uniquely identify that calculator. |
| **Character** | A single letter, digit, or symbol. **Q** is a character. **4** is a character. **%** is a character. **123** and **yo** are not characters. |
| **Compiled language** | A language that must be compiled before you can run the program. Examples include C/C++ and Pascal. |
| **Compiler** | A compiler translates high-level language source code into machine code. |
| **D-Bus** | A proprietary communication bus used between calculators, the Calculator-Based Laboratory™ (CBL™) System, the Calculator-Based Ranger™ (CBR™) and personal computers. |
| **Decimal** | The standard (base 10) system of counting, as opposed to binary (base 2) or hexadecimal (base 16). |
| **E-Bus** | Enhanced D-Bus. |
| **Entry points** | Callable locations in the base code corresponding to pieces of code that exhibit some coherent functionality. |
| **Execute** | To run a program or carry out a command. |
| **Flash-D** | Legacy TI PC bundler that packaged a calculator application with a PC downloader using a TI-GRAPH LINK™ cable. Superseded by distributing `.8xk` files and transferring them with TI Connect CE over USB. |
| **Freeware** | Programs or databases that an individual may use without payment of money to the author. Commonly, the author will copyright the work as a way of legally insisting that no one change it prior to getting approval. Commonly, the author will issue a license defining the terms under which the copyrighted program may be used. With freeware, there is no charge for the license. |
| **Garbage collection** | A procedure that automatically determines what memory a program is no longer using and recycles it for other use. This is also known as **automatic storage (or memory) reclamation**. |
| **TI.GRAPH LINK™** | Legacy TI link software and 2.5 mm serial/USB cable used to connect a calculator to a PC. Still relevant for older TI-83 Plus calculators without USB; on TI-84+ models, superseded by a standard mini-USB cable and TI Connect CE. |
| **Group certificate** | Used to identify several calculators as a single **unit**. This allows the group of calculators, or **unit**, to be assigned a new program license using only one certificate (instead of requiring a new unique unit certificate for each calculator in the group). The group certificate must be used in conjunction with the unit certificate. |
| **Hexadecimal** | Base 16 system, which is often used in computing. Counting is as follows: {0,1,2,3,4,5,6,7,8,9,A,B,C,D,E,F}. |
| **High-level language** | Any programming language that resembles English. This makes it easier for humans to understand. Unfortunately, a computer cannot understand it unless it is compiled into machine language. See also low-level language. Examples of high-level languages are C/C++, Pascal, FORTRAN, COBOL, Ada, etc. |
| **IDE** | **I**ntegrated **D**evelopment **E**nvironment. |
| **Immediate** | An addressing mode where the data value is contained within the instruction instead of being loaded from somewhere else. For example, in `LD A, 17`, **17** is an immediate value. In `LD A, B`, the value in **B** is not immediate, because it is not written into the code. |
| **Interpreted language** | A language that is changed from source code to machine language in real-time. Examples are BASIC (for the PC and the TI version, TI-BASIC) and JavaScript. Interpreted languages are often much simpler, which helps beginners get started and allows experienced programmers to write code quickly. Interpreted languages, however, are restricted in their capability, and they run slower. |
| **Instruction** | A command that tells the processor to do something, for example**, add two numbers** or **get some data from the memory**. |
| **I/O port** | An input/output interface from the calculator to the external world. It allows communication with other units, CBL™ and CBR™, and personal computers. |
| **LCD port** | An output port that drives LCD display device for use on overhead projectors. Available on the teacher’s ViewScreen™ calculator only. |
| **Low-level language** | Any programming language that does not look like English but is still to be understandable by people. It uses **words** like **add** to replace machine language instructions like **110100**. See also high-level language. |
| **Machine language** | Any programming language that consists of 1’s and 0’s (called binary), which represents instructions. A typical machine instruction could be 110100, which means **add two numbers together**. |
| **Mac Link** | Legacy Macintosh calculator-linking software. Superseded by TI Connect CE (macOS and Windows). |
| **Marked Dirty** | The graph is marked as needing to be updated. The next system routine that will affect the graph contents will cause the system to regraph all of the equations selected thereby making the graph clean. |
| **Memory** | Memory is where data is stored. On the TI-83 Plus, the main memory is the built-in 32K of RAM. This memory is composed of one-byte sections, each with a unique address. (Monochrome TI-84+ and TI-84+ SE models include 48 KB or 128 KB of physical RAM, with 32 KB mapped into `8000h`–`FFFFh` at once.) |
| **Microprocessor** | See processor. |
| **Operating System (OS)** | The software included with every new calculator. OS contains the features that are of interest to customers, as well as behind-the-scenes functionality that allows the calculator to operate and communicate. In our newer calculators, the OS is in Flash ROM, so the user can electronically upgrade it with OS. |
| **Processor** | A large computer chip that does most of the work in a computer or calculator. The processor in the TI-83 Plus is the Zilog Z80 chip. |
| **Program** | A program is a list of instructions written in sequential order for the processor to execute. |
| **Program ID number** | An ID number assigned to a particular software program. It is used during the program authentication process to match the program licenses in a unit/group certificate to the program being downloaded into the calculator. |
| **Program license** | A digital license purchased by a customer allowing the customer to authorize the download/execution of a particular software program to a specific calculator. The program licenses are assigned to and listed in the calculator unit/group certificates. |
| **Register** | A register is high-speed memory typically located directly on the processor. It is used to store data while the processor manipulates it. On the TI-83 Plus there are 14 registers. |
| **Register pair** | Two registers being used as if they were one, creating a 16-bit register. Larger numbers can be used in registered pairs than in single registers. The register pairs are `AF`, `BC`, `DE`, and `HL`. Register pairs are often used to hold addresses. |
| **Run (Busy) Indicator** | When the TI-83 Plus is calculating or graphing, a vertical moving line is displayed as a busy indicator in the top-right corner of the screen. When you pause a graph or a program, the busy indicator becomes a vertical moving dotted line. |
| **SDK** | Software Development Kit—a set of tools that allow developers to write software for specific platforms. |
| **Shareware** | Sometimes called **User Supported** or **Try Before You Buy** software. Shareware is not a particular kind of software, it is a way of marketing software. Users are permitted to try the software on their own computer systems (generally for a limited period of time) without any cost of obligation. Payment is required if the user has found the software to be useful or if the user wishes to continue using the software beyond the evaluation (trial) period.<br><br>Payment of the registration fee to the author will bring the user a license to continue using the software. Most authors will include other materials in return for the registration fee—like printed manuals, technical support, bonus or additional software, or upgrades.<br><br>Shareware is commercial software, fully protected by copyright laws. Like other business owners, shareware authors expect to earn money from making their software available. In addition, by paying, the user may then be entitled to additional functions, removal of time limiting or limits on use, removal of so-called **nag** screens, and other things as defined in the documentation provided by the program’s author. |
| **Signed application** | An application that has been digitally signed by TI. |
| **Silent link** | Computer-initiated request—protocol version of communications between the computer and the calculator. |
| **Software owner’s account** | An account set-up in the TI database listing all of the program licenses owned by a particular customer or group. The account also allows the software owner to assign a particular program to a specific calculator. |
| **Source code** | A text file containing the code, usually in a high-level or low-level programming language. |
| **TASM** | Table Assembler—a legacy DOS/Windows Z80 assembler widely used in early TI-83 Plus development. Superseded by modern assemblers such as `spasm-ng`. |
| **TI-BASIC** | The programming language commonly used on the TI-83 Plus. It is the language that is used for `PROGRAM` variables. Its main drawback is that these programs run slower, since it is an interpreted language, rather than a compiled language. |
| **TI signature** | A digital signature placed on secured documents/files such as unit and group certificates, as well as software program images. |
| **User Data Archive** | Storage for user data in the Flash ROM. In some cases, the user can choose between the amount of Flash for applets versus user data. |
| **Unique owner ID** | An alphanumeric ID assigned to the owner of a software owner’s account as a way of authorizing access to this account. Examples of the ID are mother’s maiden name, social security number, birth date, etc. |
| **Unit certificate** | A digital certificate signed by TI that lists all of the program and group licenses issued to a specific calculator. The unit certificate also includes owner ID information and the calculator serial number. |
| **Z80** | This processor is used in the TI-83 Plus. Z80 assembler is the language used to program the Z80 chip. |
| **ZDS** | Zilog Development Studio—the legacy Windows IDE recommended in the original TI-83 Plus SDK. Superseded by `spasm-ng` for Z80 assembly and `z88dk` for C. |

"""Twelve original PRLD practice papers, with matched PDF and Word memos."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
from PIL import Image, ImageDraw, ImageFont

# Progress from focused tests to the longer exam formats.
SPEC = [
 ('Test', 'Bicycle hire', 50, 4, 12, 'rides', 'Bike'),
 ('Test', 'Campus print credit', 50, 7, 15, 'pages', 'Printer'),
 ('Test', 'Community pool sessions', 50, 9, 20, 'visits', 'Swimmer'),
 ('Short exam', 'Market stall orders', 60, 3, 18, 'orders', 'Stall'),
 ('Short exam', 'Museum group bookings', 60, 6, 25, 'bookings', 'Gallery'),
 ('Mock exam', 'Sports hall equipment', 100, 5, 16, 'loans', 'Equipment'),
 ('Mock exam', 'Food garden deliveries', 100, 8, 22, 'crates', 'Delivery'),
 ('Mock exam', 'Campus shuttle service', 100, 11, 30, 'trips', 'Vehicle'),
 ('Extended exam', 'Community theatre bookings', 120, 10, 24, 'tickets', 'Booking'),
 ('Extended exam', 'Recycling centre collections', 120, 13, 32, 'bags', 'Collection'),
 ('Mock exam', 'School robotics showcase', 100, 6, 21, 'scores', 'Entry'),
 ('Extended exam', 'Water monitoring stations', 120, 12, 26, 'readings', 'Station'),
]
ALLOCATIONS = {50: [14,22,14], 60: [10,5,15,10,10,10],
               100: [20,30,20,20,10], 120: [10,10,15,20,25,20,20]}


def item(marks, prompt, answer, rubric, listing='', exhibit=()):
    assert sum(points for points, _ in rubric) == marks
    return dict(marks=marks, prompt=prompt, answer=answer, rubric=rubric,
                listing=listing, exhibit=exhibit)


def choices(n, cap, total):
    # Five choices per question, with a single defensible answer.
    return [
      ('Which index first refers to an element of a zero-based array?', ['-1','0','1','2',str(n)],1),
      (f'How many values can NUM values[{n}] store?', [str(n-1),str(n+1),str(n*2),'0',str(n)],4),
      ('Which rule accepts only scores of at least 50 and verified records?',
       ['score >= 50 AND verified','score > 50 AND verified','score >= 50 OR verified','score < 50 AND verified','NOT verified'],0),
      ('Where should a running total be set to zero?', ['After every input','After every addition','Once before processing the values','Only after printing','Inside every iteration'],2),
      ('What does a RETURN statement give to the calling code?', ['A loop counter automatically','A class definition','A file handle automatically','A result value when one is supplied','A new input prompt'],3),
      (f'What is the last valid column index in a zero-based table with {cap} columns?',
       [str(cap+1),str(cap),str(cap-1),str(cap*2),'0'],2),
      ('Which UML arrow points towards the parent class?', ['Dashed arrow with no head','Solid line with a hollow triangle','Solid diamond','Dashed circle','Double-headed flowline'],1),
      (f'If the units are {total}, 0 and {total}, what is their sum?',
       [str(total),str(total*3),'0',str(total*2),str(total+1)],3),
      ('Which operation preserves existing records and writes at the end of a file?',
       ['Read','Overwrite','Sort','Close','Append'],4),
      ('What starts a button Click handler?', ['The user activating the button','Declaring a number','Opening a database table','Ending a FOR loop','Returning from an unrelated method'],0),
    ]


def objective(n, cap, total, length):
    weight = 10 // length
    bank = choices(n, cap, total)
    items = []
    for index in range(length):
        question, options, correct = bank[(index + n) % len(bank)]
        rotation = (index + n) % len(options)
        options = options[rotation:] + options[:rotation]
        correct = (correct - rotation) % len(options)
        items.append(item(weight, question + '\n' + '\n'.join(
            f'{chr(65+i)}. {v}' for i, v in enumerate(options)
        ), f'{chr(65+correct)}. {options[correct]}', [(weight, 'Correct option')]))
    return items


def terms(extended):
    pairs = [
      ('A variable that holds a running sum.', 'Accumulator'),
      ('A function input named in the function header.', 'Parameter'),
      ('A special input value that signals the end of entry.', 'Sentinel'),
      ('A diagram shape used for input or output.', 'Parallelogram'),
      ('A value supplied by the caller when invoking a method.', 'Argument'),
    ] if not extended else [
      ('The unique value used to locate a record.', 'Key'),
      ('An action taken in response to a user event.', 'Event handler'),
      ('Restricting direct access to an object’s internal values.', 'Encapsulation'),
      ('The permitted visibility of a member, such as private or public.', 'Access modifier'),
      ('An action that causes an object to move from one state to another.', 'Transition'),
    ]
    marks=2 if extended else 1
    return [item(marks,p,a,[(marks,'Correct term')]) for p,a in pairs]


def loop_program(noun, average=True):
    output = (
        'IF count > 0 THEN\n    OUTPUT total / count\nELSE\n    OUTPUT "No data"\nENDIF'
        if average else 'OUTPUT total'
    )
    return f'''BEGIN
    DECLARE value AS NUM
    DECLARE total AS NUM
    DECLARE count AS INTEGER
    SET total = 0
    SET count = 0
    OUTPUT "Enter {noun}, or -1 to finish"
    INPUT value
    WHILE value <> -1
        SET total = total + value
        SET count = count + 1
        INPUT value
    ENDWHILE
{chr(10).join('    ' + line for line in output.splitlines())}
END'''


def parallel_program(n, noun, top=False):
    build = f'''    FOR i = 0 TO {n-1}
        INPUT labels[i]
        INPUT amounts[i]
        SET total = total + amounts[i]
    ENDFOR'''
    if top:
        action=f'''    SET high = FindExtreme(amounts, {n}, TRUE)
    SET low = FindExtreme(amounts, {n}, FALSE)
    CALL DisplayItem(labels, amounts, high)
    CALL DisplayItem(labels, amounts, low)
    OUTPUT total
END

METHOD FindExtreme(amounts AS INTEGER[], size AS INTEGER, findHigh AS BOOLEAN) RETURNS INTEGER
    DECLARE best AS INTEGER
    DECLARE i AS INTEGER
    SET best = 0
    FOR i = 1 TO size - 1
        IF findHigh THEN
            IF amounts[i] > amounts[best] THEN
                SET best = i
            ENDIF
        ELSE
            IF amounts[i] < amounts[best] THEN
                SET best = i
            ENDIF
        ENDIF
    ENDFOR
    RETURN best
ENDMETHOD

METHOD DisplayItem(labels AS STRING[], amounts AS INTEGER[], i AS INTEGER)
    OUTPUT labels[i], amounts[i]
ENDMETHOD'''
    else:
        action=f'''    SET average = total / {n}
    OUTPUT average
    FOR i = 0 TO {n-1}
        IF amounts[i] > average THEN
            OUTPUT labels[i], amounts[i]
        ENDIF
    ENDFOR
END'''
    extra = '    DECLARE high AS INTEGER\n    DECLARE low AS INTEGER' if top else '    DECLARE average AS REAL'
    return f'''BEGIN
    DECLARE labels[{n}] AS STRING
    DECLARE amounts[{n}] AS INTEGER
    DECLARE total AS INTEGER
    DECLARE i AS INTEGER
{extra}
    SET total = 0
{build}
{action}'''


def decode_case(name, rate, cap, noun, kind, number):
    marks = ALLOCATIONS[kind]
    groups = []

    def q(title, *items):
        groups.append((title, items))

    if kind == 50:
        q('Declarations and expressions',
          item(4, f'{name} charges R{rate}.50 per unit. Correct both declarations below and explain each correction.',
               f'Declare unitPrice as REAL to store {rate}.50. Declare units as INTEGER and initialise it with numeric 0.',
               [(2,'Price type and reason'),(2,'Count type, numeric initial value and reason')],
               f'DECLARE unitPrice AS INTEGER = {rate}.50\nDECLARE units AS INTEGER = "0"'),
          item(4,'Give expressions for subtotal, a 10% service fee and the amount due.',
               'subtotal = units * unitPrice; fee = subtotal * 0.10; amountDue = subtotal + fee.',
               [(1,'Multiply units and price'),(1,'Correct rate'),(1,'Apply rate to subtotal'),(1,'Add fee')]),
          item(2,'Explain one benefit of using a constant named SERVICE_RATE.',
               'One meaningful name makes the rate clear and keeps changes in one place.',
               [(1,'Readable name'),(1,'Single change location')]),
          item(4,'Define a data type and give three things a type tells you about a value.',
               'A data type describes a category of values. It indicates allowed values, supported operations and how values are represented.',
               [(1,'Definition'),(3,'One per distinct characteristic')]))
        q('Find and repair the loop',
          item(8,f'{name} processes at most {rate} valid entries. For each of three errors, explain the effect and how to fix it.',
               f'count starts at 1, so the counter does not represent zero processed entries. Start at 0. OR admits extra iterations or the sentinel. Use AND with count < {rate} and value <> -1. The input never advances. Read a new value inside the loop when another entry may be accepted.',
               [(2,'Initialisation'),(3,'Loop condition and effect'),(3,'Missing next input and effect')],
               f'SET count = 1\nINPUT value\nWHILE count < {rate} OR value <> -1\n    OUTPUT value\n    SET count = count + 1\nENDWHILE'),
          item(14,f'Write the corrected full program. Stop on -1 or after {rate} valid values, echo each accepted value and display the count.',
               'Read once before the loop and only ask again if there is capacity. The sentinel must not be echoed or counted.',
               [(3,'Declarations and zero initial count'),(2,'Priming input'),(3,'Correct combined test'),(2,'Echo and increment'),(2,'Guarded next input'),(2,'Final count and structure')],
               f'BEGIN\n    DECLARE count AS INTEGER\n    DECLARE value AS NUM\n    SET count = 0\n    INPUT value\n    WHILE count < {rate} AND value <> -1\n        OUTPUT value\n        SET count = count + 1\n        IF count < {rate} THEN\n            INPUT value\n        ENDIF\n    ENDWHILE\n    OUTPUT count\nEND'))
        solution = parallel_program(rate, noun)
        before_mean, remainder = solution.split('    SET average =', 1)
        mean, display = ('    SET average =' + remainder).split('    FOR i =', 1)
        q('Parallel arrays',
          item(6, f'Declare parallel arrays to store {rate} labels and counts of {noun}. Write the input loop and accumulate their total.',
               'Use the same index for both values and initialise the total before the input loop. The fragment starts the program.',
               [(2,'Aligned array declarations'),(3,'Read all pairs with one loop'),(1,'Accumulate')], before_mean),
          item(4, 'Using your total, calculate and display the average.',
               f'Divide by {rate}, the fixed number of records. Display the result once after input.',
               [(2,'Correct mean'),(1,'Numeric average type'),(1,'Display')], mean),
          item(4, 'Display each label and count strictly above the average.',
               'Use > to exclude ties with the mean. Use the same index to display the label and count.',
               [(1,'Loop bounds'),(1,'Strict comparison'),(2,'Matching label and count')],
               '    FOR i =' + display))
    elif kind in (60, 120):
        q('Multiple-choice questions', *objective(rate,cap,cap+rate,5 if kind==60 else 10))
        q('Name the concept', *terms(kind==120))
        q('Draw a flowchart', item(15,
            f'{name} receives non-negative counts of {noun}. Read a count, stop on -1 and display a running total after entry ends. Draw the flowchart.',
            'Initialise the total, read a value and test the sentinel. Add and read again on the true branch. Print the accumulated total on exit.',
            [(2,'Start and stop'),(2,'Initialise'),(2,'Input'),(3,'Decision and labelled branches'),(4,'Add and loop back'),(2,'Output after exit')],
            exhibit=('flow',noun)))
        q('Selection and tracing',
          item(5 if kind==60 else 10,
              f'For {name}, counts below {rate} are Low, counts from {rate} through {cap} are Standard, and larger counts are High. Write a selection fragment and trace {rate} and {cap+1}.',
              f'{rate} is Standard. {cap+1} is High. A nested IF can handle the second comparison inside ELSE.',
              [(2 if kind==60 else 4,'First comparison and Low'),(2 if kind==60 else 4,'Second comparison and remaining branches'),(1 if kind==60 else 2,'Both trace outcomes')],
              f'IF count < {rate} THEN\n    OUTPUT "Low"\nELSE\n    IF count <= {cap} THEN\n        OUTPUT "Standard"\n    ELSE\n        OUTPUT "High"\n    ENDIF\nENDIF'),
          item(5 if kind==60 else 10,
              f'For {name}, explain how AND and OR combine eligibility checks at capacity {cap}, and how NOT reverses a Boolean check. Give an example of each.',
              f'AND: count <= {cap} AND approved requires both. OR: member OR guestPass accepts either or both. NOT: NOT closed is true only when closed is false.',
              [(2 if kind==60 else 4,'AND and valid example'),(2 if kind==60 else 4,'OR and valid example'),(1 if kind==60 else 2,'NOT and valid example')]))
        if kind == 120:
            groups[-1][1][1].update(item(10,
                f'A zero-based grid stores {noun} for 2 teams across 3 days. The rows are [2, {rate}, 4] and [3, 1, {cap}]. State the shape, show the element at row 1 column 2, then write the loops that display the sum of each row.',
                f'The grid has 2 rows and 3 columns. Cell [1][2] holds {cap}. The row totals are {rate+6} and {cap+4}. Reset the total inside the outer loop.',
                [(2,'Shape and cell value'),(2,'Outer row loop'),(2,'Inner column loop'),(2,'Reset and accumulate'),(2,'Output after each row')],
                'FOR row = 0 TO 1\n    SET total = 0\n    FOR col = 0 TO 2\n        SET total = total + grid[row][col]\n    ENDFOR\n    OUTPUT total\nENDFOR'))
        if kind == 60:
            q('Arrays',
              item(5,f'Declare an array of {rate} names for {name}. Identify its identifier, element type, size and final valid index.',
                   f'DECLARE names[{rate}] AS STRING. Identifier names, type STRING, capacity {rate}, last index {rate-1}.',
                   [(1,'Declaration'),(4,'One per identified component')]),
              item(5,'Write a loop to read a name into each valid element.',
                   'Begin at index 0 and finish at the last valid index. The input writes to the matching element.',
                   [(2,'Loop including both endpoints'),(2,'Indexed input'),(1,'Loop closure')],
                   f'FOR i = 0 TO {rate-1}\n    INPUT names[i]\nENDFOR'))
            q('Methods',
              item(8,f'Write a function for {name} that receives a count and returns its charge at R{rate} per unit.',
                   'The function receives data, calculates the result and returns the result to the caller.',
                   [(3,'Header, parameter and return type'),(3,'Correct calculation'),(2,'Return and closure')],
                   f'METHOD Charge(count AS INTEGER) RETURNS NUM\n    RETURN count * {rate}\nENDMETHOD'),
              item(2,'Extend the header so that a caller can provide the unit price.',
                   'METHOD Charge(count AS INTEGER, unitPrice AS NUM) RETURNS NUM',
                   [(1,'Second numeric parameter'),(1,'Preserves result type')]))
        else:
            q('Methods, IPO and class diagrams',
              item(6,'Identify the three main parts of the function below and state what each does.',
                   'Header: names Scale and declares its parameter and result type. Body: calculates and returns the result. Terminator: ENDMETHOD marks its end.',
                   [(2,'Header'),(2,'Body'),(2,'Terminator')],
                   f'METHOD Scale(count AS INTEGER) RETURNS NUM\n    RETURN count * {rate}\nENDMETHOD'),
              item(9,f'Draw an input, processing, output table for billing {noun} at R{rate} per unit plus 10% service fee. Include the quantity and rate on the report.',
                   f'Input: quantity. Given constants: unit rate R{rate}, service rate 0.10. Processing: subtotal = quantity * unitRate; fee = subtotal * 0.10; total = subtotal + fee. Output: quantity, unit rate and total.',
                   [(3,'Inputs and given constants'),(3,'Three calculations'),(3,'Three outputs')]),
              item(10,f'From the {type_name(number)} class description below, explain the role of visibility, a getter and a setter. Show the effect of setting a count of -1 if the setter rejects negative values.',
                   'Private count is accessed through public operations. The getter returns the stored value, and the setter checks and changes it. A rejected negative value leaves the previously stored value unchanged.',
                   [(3,'Private field and public interface'),(2,'Getter purpose'),(3,'Setter validation and update'),(2,'Reject and preserve state')],
                   f'{type_name(number)}\n- count : INTEGER\n+ GetCount() : INTEGER\n+ SetCount(value : INTEGER) : VOID'))
            q('Inheritance and file operations',
              item(10,f'Write a base class {type_name(number)} with a protected reference and a child class Priority{type_name(number)} with one private priority value. Explain the relationship and why protected matters.',
                   'The child is a specialised kind of the parent and inherits its accessible members. Protected permits access inside the parent and its derived class under this notation.',
                   [(3,'Base and protected field'),(3,'Child and INHERITS'),(2,'Typed private child field'),(2,'Correct explanation')],
                   f'CLASS {type_name(number)}\n    PROTECTED reference AS STRING\nENDCLASS\n\nCLASS Priority{type_name(number)} INHERITS {type_name(number)}\n    PRIVATE priority AS INTEGER\nENDCLASS'),
              item(10,f'Write pseudocode to append a label and count of {noun} to a file. Prompt whether to add another record after each write.',
                   'Open in append mode so existing records remain. Store both fields as one record, then close the file after the final response.',
                   [(2,'Open in append mode'),(2,'Read both fields'),(2,'Write one record'),(2,'Repeat based on response'),(2,'Close and end')],
                   f'BEGIN\n    DECLARE label AS STRING\n    DECLARE count AS INTEGER\n    DECLARE again AS STRING\n    OPEN "practice-{number:02d}.dat" FOR APPEND\n    REPEAT\n        INPUT label\n        INPUT count\n        WRITE RECORD label, count\n        OUTPUT "Add another? Y or N"\n        INPUT again\n    UNTIL again <> "Y"\n    CLOSE FILE\nEND'))
            q('Interfaces and state transitions',
              item(4,'Name the four controls described in this interface sketch: A accepts a typed label; B triggers Save; C shows a message; D shows several saved records.',
                   'A text box; B button; C label or status text; D list box or list view.',
                   [(4,'One per correctly identified control')]),
              item(16,f'A {name.lower()} request starts as Draft. Submit changes it to Submitted. Approve changes it to Approved. Collect changes it to Completed. Cancel is possible only while Submitted and leads to Cancelled. Draw the state diagram.',
                   'Draft is the initial state. Completion and cancellation terminate their respective paths. Only Submitted has a Cancel transition.',
                   [(2,'Initial marker and entry to Draft'),(5,'One per state'),(4,'One per correctly labelled transition'),(3,'Correct direction and cancellation only from Submitted'),(2,'Both terminal outcomes')],
                   exhibit=('states','request')))
    else:
        q('Problem solving and structured design',
          item(6,f'{name} records incomplete entries. Select two solution-development steps. For each, name it, explain it and show how it prevents a specific error.',
               f'Design the algorithm: outline validation before accepting counts so incomplete {noun} cannot be stored. Implement the algorithm: translate the design into structured code and check each condition against the agreed rule.',
               [(3,'First step with explanation and application'),(3,'Second step with explanation and application')]),
          item(4,'Identify and describe two release-stage development activities.',
               'Testing checks normal, boundary and invalid values. Deployment preparation packages the tested version and prepares user instructions.',
               [(2,'First activity and description'),(2,'Second activity and description')]),
          item(2,'Explain why each activity in Q1.2 matters before release.',
               'Testing catches incorrect results. Deployment preparation helps staff start with the correct version and understand the input rules.',
               [(1,'First reason'),(1,'Second reason')]),
          item(2,'Define a runtime error.',
               'A runtime error occurs while a program is executing and disrupts the operation.',
               [(2,'Definition')]),
          item(2,'Give one runtime-error example and its effect in this system.',
               'Dividing by zero when no entries were accepted can stop the calculation and leave the report without an average.',
               [(1,'Example'),(1,'Effect')]),
          item(4,'Explain two reasons to use structured programming in this system.',
               'Named building blocks make rules easier to find and update. Clear sequence, selection and repetition make individual paths easier to test.',
               [(2,'Maintenance reason applied'),(2,'Testing or clarity reason applied')]))
        q('Selection, flowchart reasoning and repetition',
          item(10,f'{name} applies a levy of 0% below {rate} units, 5% from {rate} through {cap}, and 12% above {cap}. The unit price is R{rate}. Write a fragment using an existing count to display the amount due.',
               'Use the boundaries in order. The levy is a percentage of the subtotal, then added to it.',
               [(4,'Three rates and inclusive boundaries'),(2,'Subtotal'),(2,'Levy and final total'),(2,'Output and structure')],
               f'IF count < {rate} THEN\n    SET levyRate = 0\nELSEIF count <= {cap} THEN\n    SET levyRate = 0.05\nELSE\n    SET levyRate = 0.12\nENDIF\nSET subtotal = count * {rate}\nSET due = subtotal + subtotal * levyRate\nOUTPUT due'),
          item(10,f'Name the decision and input/output symbols and identify one use of each. Trace count = {cap}, state the calculation for amount due, and explain the purpose of flowlines.',
               f'Diamond: compare count with a boundary. Parallelogram: display amount due. At {cap}, choose 5%. Subtotal R{cap*rate}, amount due R{cap*rate*1.05:.2f}. Flowlines connect symbols and show direction.',
               [(2,'Decision'),(2,'Input/output'),(2,'Boundary and rate'),(2,'Amount due'),(2,'Flowlines')]),
          item(10,f'Write a complete sentinel program that reads quantities of {noun} until -1 and displays the total.',
               'Read before testing and again inside the loop. Add only non-sentinel quantities and display the total once.',
               [(2,'Declarations and total initialisation'),(2,'Priming input'),(2,'Loop condition'),(2,'Accumulate and read again'),(2,'Output and closure')],
               loop_program(noun,False)))
        q('Debug and trace',
          item(8,'Identify four errors in the average calculation below. Name each type and give a correction.',
               'Boundary error: use <> -1 so that the sentinel is not processed. Logic error: add value to total. Logic error: increment count by one. Empty-input error: check count > 0 before dividing.',
               [(2,'One per error, including correction')]*4,
               'SET total = 0\nSET count = 0\nINPUT value\nWHILE value >= -1\n    SET total = total + 1\n    SET count = count + value\n    INPUT value\nENDWHILE\nOUTPUT total / count'),
          item(8,'Write the corrected full pseudocode. Assume that each input is non-negative or -1.',
               'Stop on -1 and guard the average calculation when count is zero.',
               [(2,'Declarations and initialisation'),(2,'Correct loop and input'),(2,'Correct total and count'),(2,'Guard and output')],
               loop_program(noun)),
          item(4,f'Trace inputs {rate}, {cap}, -1. Give total, count and output. State what happens if -1 is first.',
               f'Total {rate+cap}; count 2; average {(rate+cap)/2:g}. With -1 first, the program prints No data.',
               [(1,'Total'),(1,'Count'),(1,'Average'),(1,'Empty input')]))
        q('Parallel arrays and methods',
          item(20,f'Track {rate} labels and counts of {noun} in parallel arrays. Read every pair. Use a returning function FindExtreme twice to get the highest and lowest indices, then pass each index to DisplayItem. Display the total in the main program. If values tie, use the first index.',
               'Keep the arrays aligned at the same index. Start the candidate index at 0. Strict comparisons preserve the earliest tie. The procedure displays the matching label and count.',
               [(4,'Declarations, indexed input and loop'),(3,'Total calculated and displayed'),(6,'Function, comparisons, initial candidate and result'),(3,'Calls for high and low'),(4,'Parameterized display procedure and paired values')],
               parallel_program(rate,noun,True)))
        if number == 7:
            alternate = parallel_program(rate, noun)
            alternate = alternate[:alternate.index('    SET average =')].replace('    DECLARE average AS REAL\n', '')
            alternate += f'''    CALL DisplayReport(labels, amounts, {rate})
    OUTPUT total
END

METHOD DisplayReport(labels AS STRING[], amounts AS INTEGER[], size AS INTEGER)
    DECLARE i AS INTEGER
    FOR i = 0 TO size - 1
        OUTPUT labels[i], amounts[i]
    ENDFOR
ENDMETHOD'''
            groups[-1][1][0].update(item(20,
               f'The garden stores {rate} delivery labels and crate counts in parallel arrays. Read both arrays, calculate the total in the main program, and pass both arrays and their size to DisplayReport. Print each label with its count inside the procedure. Print the total in the main program.',
               'Use the same index to pair the label with the count. Pass the arrays and size to the procedure. The main program keeps the total.',
               [(4,'Declarations and initialisation'),(4,'Read all aligned pairs'),(3,'Calculate the total'),(5,'Correct procedure header and call'),(3,'Display each pair'),(1,'Print the total from main')],
               alternate))
        q('Object-oriented concepts',
          item(4,f'Explain a class and an object using {type_name(number)} in the {name.lower()} system.',
               f'{type_name(number)} is a blueprint defining shared fields and operations. One specific {type_name(number).lower()} with reference R-{number:02d} is an object or instance.',
               [(2,'Class definition and example'),(2,'Object definition and example')]),
          item(2,'Define a program hierarchy chart.',
               'A diagram that shows how a main program is decomposed into modules and which modules call others.',
               [(1,'Main program and modules'),(1,'Calling relationship')]),
          item(4,f'Explain polymorphism using a standard and priority {type_name(number).lower()} that display different information through the same Display method. State one benefit.',
               'A shared operation can use different implementations depending on the runtime object. Each subtype overrides Display. The caller can use one call even when new subtypes are added.',
               [(1,'Definition'),(2,'Shared call and subtype behaviour'),(1,'Benefit')]))
    if number == 6:
        groups[2] = ('Debug and test a search', (
            item(8, 'The equipment office must return the first position of a requested label. If it is missing, return -1. Find four defects in this fragment and show how to repair them.',
                 'Use -1 as the missing result because index 0 is valid. Start at index 0. Replace <= size with < size for zero-based bounds. Stop after the first match so a later duplicate cannot replace it.',
                 [(2,'Missing-result value'),(2,'Initial index'),(2,'Upper bound'),(2,'First match')],
                 'SET found = 0\nSET i = 1\nWHILE i <= size\n    IF labels[i] = target THEN\n        SET found = i\n    ENDIF\n    SET i = i + 1\nENDWHILE\nOUTPUT found'),
            item(8, 'Write a corrected pseudocode fragment. Assume labels, target and size already exist. The same solution must handle an empty collection.',
                 'Use a linear search because the input order is unknown. Check the bounds before accessing an element. No element is accessed when size is zero.',
                 [(2,'Declare and initialise i and found'),(2,'Guard the array access and stop after a match'),(2,'Record the correct index and advance'),(2,'Display the result, including -1 when missing')],
                 'DECLARE i AS INTEGER\nDECLARE found AS INTEGER\nSET i = 0\nSET found = -1\nWHILE i < size AND found = -1\n    IF labels[i] = target THEN\n        SET found = i\n    ENDIF\n    SET i = i + 1\nENDWHILE\nOUTPUT found'),
            item(4, 'Choose two test cases that together catch the duplicate-label and empty-list errors. Give the expected outputs and explain what each checks.',
                 'Search for "Cone" in ["Cone", "Mat", "Cone"]. Expect 0, proving the first duplicate wins and index 0 is valid. Search for "Cone" in an empty array. Expect -1 with no array access.',
                 [(2,'Duplicate fixture with correct result and reason'),(2,'Empty fixture with correct result and reason')]),
        ))
    if number == 8:
        groups[1][1][2].update(item(10,
            'The shuttle stops at four numbered stops in order. At each stop, enter zero or more group sizes, followed by -1 for that stop. Display the boarding total per stop and then the route total. Choose appropriate conditions for both levels of repetition and write a complete solution.',
            'Use a counted outer loop because there are exactly four stops. Use a sentinel loop inside because each stop has an unknown number of groups. Reset the stop total for each stop. Initialise the route total once.',
            [(2,'Declarations and one route initialisation'),(2,'Four-stop outer loop and per-stop reset'),
             (2,'Priming input and sentinel loop'),(2,'Accumulate and read again'),(2,'Per-stop and final route output')],
            '''BEGIN
    DECLARE stopNumber AS INTEGER
    DECLARE groupSize AS INTEGER
    DECLARE stopTotal AS INTEGER
    DECLARE routeTotal AS INTEGER
    SET routeTotal = 0
    FOR stopNumber = 1 TO 4
        SET stopTotal = 0
        INPUT groupSize
        WHILE groupSize <> -1
            SET stopTotal = stopTotal + groupSize
            INPUT groupSize
        ENDWHILE
        OUTPUT stopNumber, stopTotal
        SET routeTotal = routeTotal + stopTotal
    ENDFOR
    OUTPUT routeTotal
END'''))
    if number == 10:
        groups[3][1][1].update(item(10,
            'A recycling centre counts bags for three teams over four shifts. Its grid rows are [0, 8, 4, 2], [5, 5, 2, 2], and [1, 0, 0, 0]. Decide how to use the grid to find the team with the largest total. Write the pseudocode to display the winning zero-based row index and its total. Keep the earliest team if totals tie, then give the expected outputs for the supplied grid.',
            'Use one loop for teams and one for shifts. Row totals are 14, 14 and 1. The result is row 0 with 14 bags. Start bestTotal below the minimum valid total and replace the best row only when the new total is strictly larger.',
            [(2,'Correct row and column bounds'),(2,'Reset and calculate each row total'),(2,'Track the best row and sum'),
             (2,'Strict comparison and output both results'),(2,'Expected row 0 and total 14')],
            '''SET bestTotal = -1
FOR row = 0 TO 2
    SET rowTotal = 0
    FOR col = 0 TO 3
        SET rowTotal = rowTotal + grid[row][col]
    ENDFOR
    IF rowTotal > bestTotal THEN
        SET bestTotal = rowTotal
        SET bestRow = row
    ENDIF
ENDFOR
OUTPUT bestRow, bestTotal'''))
    if number == 11:
        groups[3] = ('Sort linked scores and display a report', (
            item(20,
                 'A robotics showcase records four team names and scores in parallel arrays. Read each pair and sort the teams by descending score. Teams with equal scores must stay in their original order. Then call a procedure that displays both arrays in order. Trace the final report for Blue 12, Red 19, Green 12 and Gold 15.',
                 'Use a stable bubble sort. Swap adjacent items only when the left score is strictly lower. Swap the two team names at the same time. The report is Red 19, Gold 15, Blue 12, Green 12.',
                 [(4,'Declare both arrays and read all pairs'),(4,'Correct bubble-sort loop bounds'),
                  (5,'Strict comparison and both swaps'),(4,'Procedure call, parameters and displayed pairs'),
                  (3,'Correct report and ties in original order')],
                 '''BEGIN
    DECLARE teams[4] AS STRING
    DECLARE scores[4] AS INTEGER
    DECLARE i AS INTEGER
    DECLARE last AS INTEGER
    DECLARE scoreSwap AS INTEGER
    DECLARE teamSwap AS STRING
    FOR i = 0 TO 3
        INPUT teams[i]
        INPUT scores[i]
    ENDFOR
    FOR last = 3 TO 1 STEP -1
        FOR i = 0 TO last - 1
            IF scores[i] < scores[i + 1] THEN
                SET scoreSwap = scores[i]
                SET scores[i] = scores[i + 1]
                SET scores[i + 1] = scoreSwap
                SET teamSwap = teams[i]
                SET teams[i] = teams[i + 1]
                SET teams[i + 1] = teamSwap
            ENDIF
        ENDFOR
    ENDFOR
    CALL PrintReport(teams, scores, 4)
END

METHOD PrintReport(teams AS STRING[], scores AS INTEGER[], size AS INTEGER)
    DECLARE i AS INTEGER
    FOR i = 0 TO size - 1
        OUTPUT teams[i], scores[i]
    ENDFOR
ENDMETHOD'''),
        ))
    if number == 12:
        groups[3][1][1].update(item(10,
            'A grid stores three monitoring stations as rows and four hours as columns. The rows are [8, -1, 6, -1], [10, -1, 8, 4] and [12, -1, -1, 8]. A value of -1 means missing. Write pseudocode to display the mean of the valid readings for each hour, or No readings if it has none. Give the four expected results.',
            'For each column, visit every row. Reset both sum and count when starting a column. Ignore -1, and divide only if the count is positive. Expected in order: 10, No readings, 7, 6.',
            [(2,'Column-first traversal and correct bounds'),(2,'Reset both accumulators'),
             (2,'Skip missing readings and update both accumulators'),(2,'Guard division and display'),(2,'Four correct outcomes')],
            '''DECLARE hour AS INTEGER
DECLARE station AS INTEGER
DECLARE total AS NUM
DECLARE count AS INTEGER
FOR hour = 0 TO 3
    SET total = 0
    SET count = 0
    FOR station = 0 TO 2
        IF grid[station][hour] <> -1 THEN
            SET total = total + grid[station][hour]
            SET count = count + 1
        ENDIF
    ENDFOR
    IF count > 0 THEN
        OUTPUT total / count
    ELSE
        OUTPUT "No readings"
    ENDIF
ENDFOR'''))
    assert [sum(i['marks'] for i in items) for _,items in groups] == marks
    return groups


def type_name(number):
    return SPEC[number-1][-1]


def draw_diagram(path, diagram, noun):
    im=Image.new('RGB',(880,650),'white')
    d=ImageDraw.Draw(im)
    try:
        font=ImageFont.truetype('DejaVuSans.ttf',21)
    except OSError:
        font=ImageFont.load_default()
    ink='#172943'

    def text(x,y,label):
        d.text((x,y),label,font=font,fill=ink,anchor='mm')

    def arrow(points):
        d.line(points,fill=ink,width=3)
        x,y=points[-1]
        dx,dy=x-points[-2][0],y-points[-2][1]
        if abs(dx)>abs(dy):
            s=1 if dx>0 else -1
            d.polygon([(x,y),(x-11*s,y-6),(x-11*s,y+6)],fill=ink)
        else:
            s=1 if dy>0 else -1
            d.polygon([(x,y),(x-6,y-11*s),(x+6,y-11*s)],fill=ink)

    def box(x,y,label,shape='process'):
        if shape=='start':
            d.rounded_rectangle((x-126,y-24,x+126,y+24),radius=22,outline=ink,width=3)
        elif shape=='decision':
            d.polygon([(x,y-39),(x+147,y),(x,y+39),(x-147,y)],outline=ink,width=3)
        elif shape=='io':
            d.polygon([(x-116,y-24),(x+136,y-24),(x+116,y+24),(x-136,y+24)],outline=ink,width=3)
        else:
            d.rectangle((x-126,y-24,x+126,y+24),outline=ink,width=3)
        text(x,y,label)

    if diagram=='flow':
        for x,y,label,shape in [(355,45,'Start','start'),(355,120,'total = 0','process'),
            (355,200,'Read '+noun,'io'),(355,295,'value <> -1?','decision'),
            (355,404,'total = total + value','process'),(700,295,'Display total','io'),
            (700,404,'Stop','start')]:
            box(x,y,label,shape)
        for points in [[(355,69),(355,96)],[(355,144),(355,176)],[(355,224),(355,256)],
                       [(355,334),(355,380)],[(502,295),(564,295)],[(700,319),(700,380)],
                       [(229,404),(95,404),(95,200),(219,200)]]:
            arrow(points)
        text(385,354,'Yes')
        text(531,273,'No')
    else:
        for y,label in [(55,'Draft'),(165,'Submitted'),(275,'Approved'),(385,'Completed')]:
            box(330,y,label)
        box(720,165,'Cancelled')
        d.ellipse((322,0,338,16),fill=ink)
        arrow([(330,17),(330,31)])
        for y,label in [(55,'Submit'),(165,'Approve'),(275,'Collect')]:
            arrow([(330,y+24),(330,y+86)])
            text(387,y+55,label)
        arrow([(456,165),(594,165)])
        text(523,144,'Cancel')
        for x,y in [(330,385),(720,165)]:
            arrow([(x,y+24),(x,y+68)])
            d.ellipse((x-9,y+70,x+9,y+88),outline=ink,width=2)
            d.ellipse((x-5,y+74,x+5,y+84),fill=ink)
    im.crop((0,0,880,500)).save(path)


def build_practice_exams(Resource, output):
    papers=[]
    with TemporaryDirectory() as folder:
        for number,(kind,name,total,rate,cap,noun,_) in enumerate(SPEC,1):
            parts=decode_case(name,rate,cap,noun,total,number)
            minutes={50:60,60:75,100:120,120:150}[total]
            pair={}
            for memo in (False,True):
                label='Marking memo' if memo else 'Question paper'
                document=Resource(f'PRLD5121 Practice Paper {number:02d} . {label}')
                mark_summary = f' . {total} marks' if memo else ''
                document.p(f'{kind} . {name}{mark_summary} . Suggested time {minutes} minutes')
                document.p('Original StudyLab practice material. Use zero-based arrays. Use consistent pseudocode notation. Answer every question. Show calculations, tests and diagrams where requested.')
                if memo:
                    document.table([['Question','Topic','Marks']]+[
                        [str(i),title,str(sum(x['marks'] for x in items))]
                        for i,(title,items) in enumerate(parts,1)], proportions=(0.16, 0.68, 0.16))
                else:
                    document.table([['Question','Topic']]+[
                        [str(i),title] for i,(title,_) in enumerate(parts,1)
                    ], proportions=(0.18, 0.82))
                for i,(title,items) in enumerate(parts,1):
                    question_marks = f' . {sum(x["marks"] for x in items)} marks' if memo else ''
                    document.h(f'Question {i} . {title}{question_marks}')
                    for j,entry in enumerate(items,1):
                        unit = 'mark' if entry['marks'] == 1 else 'marks'
                        item_marks = f' . {entry["marks"]} {unit}' if memo else ''
                        document.h(f'Q{i}.{j}{item_marks}',2)
                        document.p(entry['prompt'])
                        if not memo and entry['listing'] and (total==50 and (i,j) in [(1,1),(2,1)] or
                                total==100 and (i,j)==(3,1) or total==120 and (i,j) in [(5,1),(5,3)]):
                            document.code(entry['listing'])
                        if memo:
                            document.p(entry['answer'])
                            if entry['listing'] and not (total==50 and (i,j) in [(1,1),(2,1)] or
                                    total==100 and (i,j)==(3,1) or total==120 and (i,j) in [(5,1),(5,3)]):
                                document.code(entry['listing'])
                            if entry['exhibit']:
                                image=Path(folder)/f'paper-{number}-{i}-{j}.png'
                                draw_diagram(image,*entry['exhibit'])
                                document.image(image,'Model diagram')
                            document.table([['Award marks for','Marks']]+[
                                [criterion,str(points)] for points,criterion in entry['rubric']], proportions=(0.84, 0.16))
                document.h('End of memo' if memo else 'End of paper')
                if memo:
                    document.p(f'Total . {total} marks')
                base=f'PRLD5121-Paper-{number:02d}-'+('Memo' if memo else 'Questions')
                document.save(base,word=True)
                pair['memo' if memo else 'questions']=base
            papers.append(dict(number=number,title=name,style=kind,marks=total,minutes=minutes,**pair))
    archive = 'PRLD5121-Twelve-Practice-Papers-and-Memos.zip'
    with ZipFile(output / archive, 'w', ZIP_DEFLATED) as bundle:
        position = 0
        for paper in papers:
            for key in ('questions', 'memo'):
                for suffix in ('pdf', 'docx'):
                    position += 1
                    filename = f'{paper[key]}.{suffix}'
                    entry = ZipInfo(f'{position:02d}-{filename}', (2026, 1, 1, 0, 0, 0))
                    entry.compress_type = ZIP_DEFLATED
                    bundle.writestr(entry, (output / filename).read_bytes())
    # Keep older direct download links usable.
    (output / 'PRLD5121-Ten-Practice-Papers-and-Memos.zip').write_bytes((output / archive).read_bytes())
    return dict(archive=archive, papers=papers)

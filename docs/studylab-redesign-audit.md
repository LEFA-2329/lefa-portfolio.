# StudyLab redesign audit

## Stage 1. Downloads and resource navigation

The public catalogue lists seven revision packs. The deployment builds the documents, numbers them in study order and checks every ZIP before publishing. Editable PowerPoint remains available as a separate download. WEDE, C# and Docker project ZIPs contain a setup guide and Word source listings. Original C# and Docker files are still available individually from their lessons.

## Stage 2. Match materials to learning outcomes

| Module | Online teaching inventory | Resource review priority |
| --- | --- | --- |
| PRLD5121 | 22 core lessons and 3 offline extensions | Cross-check the 66-slide revision deck against extension topics and the practice papers. |
| WEDE5020 | 7 units and 19 lessons | The deck now follows the 19 online lessons, with GitHub terminal, CSS layout and animation practice. Review the presentation in class for pacing and readability. |
| DATA6211 | 6 units and 18 lessons | The expanded pack covers all six units and 18 lessons, with 72 tasks and answers. SQL listings use the current workspace examples. |
| DATA6222 | 9 units and 27 lessons | The guide and slides now cover all 9 units and 27 lessons. The workbook and memo contain 81 tasks. The guide includes the SQL Server practice setup. |
| Advanced Database | 9 units and 11 lessons, plus 3 Hadoop lessons | Map the 5 revision chapters to advanced topics and review Hadoop coverage separately. |
| PROG6212 | 5 units and 29 lessons | Compare the 24-slide deck and 5 revision chapters with the full lesson sequence, from C# language features to API and database work. |
| Docker | 2 units and 7 lessons | Check the 24-slide deck, commands and expected results against the seven current projects. |

Review each outcome against an explanation, a worked example, an independent task and a worked answer. Check that the slides are readable on screen and in print. Include the exact schema, input, files or runtime prerequisites students need to reproduce each example.

## Stage 3. Review the shared interface and interactive work

Check module navigation, lesson progression, spacing, keyboard focus and zoom at desktop and phone widths. Exercise the pseudocode tracer, diagrams, SQL practice, code previews, quiz feedback, progress backup and downloads from their normal entry points. The automated tests cover existing behaviour. Visual and manual teaching checks are also needed.

## Follow-up after the module companions

| Priority | Review area | Acceptance check |
| --- | --- | --- |
| 1 | Student navigation | A student can open the companion from each module home, jump between its sections without losing open examples, then reach the lesson or its study pack. |
| 2 | Responsive and keyboard review | Check the module home, a lesson, practice, downloads and companion on phone and desktop widths. Confirm menu access, focus order, card gaps and code scrolling. |
| 3 | Teaching coverage | Compare each module's current outcomes with explanations, worked examples, tasks and answers in its companion, deck and study pack. Continue through Advanced Database, PROG6212 and Docker. |
| 4 | Practical flows and release checks | Verify a full pseudocode trace, flowchart export, SQL answer check, WEDE preview and progress restore. Keep link, ZIP and automated checks in the deployment workflow. Run native SQL Server, .NET and Docker samples in the documented environments. |

The first navigation improvements are the companion shortcut on each module home and in-place section jumps. A local scan of the published-page templates found no missing root-relative link destinations. Generated pages, document archives and the existing test suite provide release checks alongside the remaining browser and native-environment review.

The mobile Topics menu now moves focus to the module picker, supports Escape and outside dismissal, and keeps the covered main content out of the tab order while open. A visual viewport sweep remains separate from these keyboard changes.

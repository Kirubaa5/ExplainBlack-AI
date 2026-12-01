import json
import os

TOPICS_DATA = {
    "python": [
        {
            "topic_id": "python.variables",
            "title": "Names and shared mutable objects",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "python.binding", "definition": "A Python assignment binds a name to an object.", "weight": 1.0, "required": True, "reference_explanations": ["A Python assignment binds a name to an object."], "prerequisite_ids": [], "misconceptions": [{"misconception_id": "python.binding.wrong", "example": "Assignment always makes a separate copy of the object.", "correction": "A Python assignment binds a name to an object."}]},
                {"concept_id": "python.shared_mutation", "definition": "Two names can reference the same mutable list and observe its mutation.", "weight": 2.0, "required": True, "reference_explanations": ["Two names can reference the same mutable list and observe its mutation."], "prerequisite_ids": ["python.binding"], "misconceptions": [{"misconception_id": "python.shared_mutation.wrong", "example": "Appending through one alias cannot change what another alias observes.", "correction": "Two names can reference the same mutable list and observe its mutation."}]}
            ],
            "questions": [
                {"question_id": "python.variables.q1", "target_concept_ids": ["python.binding"], "kind": "initial", "prompt": "If b = a and a is a list, what does assignment do?"}
            ],
            "challenges": [
                {"challenge_id": "python.variables.c1", "target_concept_ids": ["python.binding", "python.shared_mutation"], "prompt": "A shopping list is assigned to two names. One view appends an item. Explain what both views show.", "expected_reasoning": "Assignment binds names; mutable objects show shared state.", "rubric_steps": [{"criterion": "Assignment binds name", "weight": 1.0}]}
            ]
        },
        {
            "topic_id": "python.data_types",
            "title": "Built-in Data Types and Immutability",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "python.immutability", "definition": "Immutable types like strings and tuples cannot be modified in place.", "weight": 2.0, "required": True, "reference_explanations": ["Immutable types cannot be changed after creation."], "prerequisite_ids": ["python.binding"], "misconceptions": [{"misconception_id": "python.immutability.wrong", "example": "You can modify characters of a string in place.", "correction": "Strings are immutable."}]}
            ],
            "questions": [
                {"question_id": "python.data_types.q1", "target_concept_ids": ["python.immutability"], "kind": "initial", "prompt": "Why does attempting to modify a string index raise a TypeError?"}
            ],
            "challenges": [
                {"challenge_id": "python.data_types.c1", "target_concept_ids": ["python.immutability"], "prompt": "Explain immutability with a string example.", "expected_reasoning": "New string object is created on modification.", "rubric_steps": [{"criterion": "Explanation of immutability", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "python.operators",
            "title": "Operators and Precedence",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "python.identity_vs_equality", "definition": "The 'is' operator checks object identity while '==' checks value equality.", "weight": 2.0, "required": True, "reference_explanations": ["'is' checks memory address identity, '==' checks value equality."], "prerequisite_ids": ["python.binding"], "misconceptions": [{"misconception_id": "python.identity.wrong", "example": "'is' and '==' always mean the same thing.", "correction": "'is' checks identity."}]}
            ],
            "questions": [
                {"question_id": "python.operators.q1", "target_concept_ids": ["python.identity_vs_equality"], "kind": "initial", "prompt": "What is the difference between a == b and a is b?"}
            ],
            "challenges": [
                {"challenge_id": "python.operators.c1", "target_concept_ids": ["python.identity_vs_equality"], "prompt": "Compare identity and equality for two lists with identical elements.", "expected_reasoning": "Equal values but distinct identity.", "rubric_steps": [{"criterion": "Distinguishes identity and equality", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "python.control_flow",
            "title": "Conditional Statements",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "python.truthiness", "definition": "Python evaluates various objects as truthy or falsy in conditional contexts.", "weight": 1.5, "required": True, "reference_explanations": ["Empty containers, zero numbers, and None are falsy."], "prerequisite_ids": [], "misconceptions": [{"misconception_id": "python.truthiness.wrong", "example": "Only True and False boolean literals work in ifs.", "correction": "Any object has a truth value."}]}
            ],
            "questions": [
                {"question_id": "python.control_flow.q1", "target_concept_ids": ["python.truthiness"], "kind": "initial", "prompt": "Is an empty list evaluated as truthy or falsy?"}
            ],
            "challenges": [
                {"challenge_id": "python.control_flow.c1", "target_concept_ids": ["python.truthiness"], "prompt": "Explain how truthiness works in conditional branches.", "expected_reasoning": "Built-in types evaluate to boolean truth values.", "rubric_steps": [{"criterion": "Explains truthiness", "weight": 1.5}]}
            ]
        },
        {
            "topic_id": "python.functions",
            "title": "Functions, Scope and Arguments",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "python.default_arguments", "definition": "Default mutable arguments are evaluated once at function definition time.", "weight": 2.5, "required": True, "reference_explanations": ["Default mutable arguments persist across function calls."], "prerequisite_ids": ["python.binding"], "misconceptions": [{"misconception_id": "python.default_args.wrong", "example": "Default mutable arguments are re-initialized on every call.", "correction": "Default arguments are evaluated once."}]}
            ],
            "questions": [
                {"question_id": "python.functions.q1", "target_concept_ids": ["python.default_arguments"], "kind": "initial", "prompt": "What is the pitfall of using def f(lst=[]): in Python?"}
            ],
            "challenges": [
                {"challenge_id": "python.functions.c1", "target_concept_ids": ["python.default_arguments"], "prompt": "Demonstrate why default mutable arguments cause shared state bugs.", "expected_reasoning": "Evaluated at definition time.", "rubric_steps": [{"criterion": "Explains definition-time evaluation", "weight": 2.5}]}
            ]
        },
        {
            "topic_id": "python.collections",
            "title": "Lists, Tuples, Dictionaries and Sets",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "python.dict_keys", "definition": "Dictionary keys must be hashable objects.", "weight": 2.0, "required": True, "reference_explanations": ["Hashable types like strings and numbers can be dict keys."], "prerequisite_ids": ["python.immutability"], "misconceptions": [{"misconception_id": "python.dict_keys.wrong", "example": "Lists can be used as dictionary keys.", "correction": "Lists are unhashable and cannot be keys."}]}
            ],
            "questions": [
                {"question_id": "python.collections.q1", "target_concept_ids": ["python.dict_keys"], "kind": "initial", "prompt": "Why can a tuple be a dictionary key while a list cannot?"}
            ],
            "challenges": [
                {"challenge_id": "python.collections.c1", "target_concept_ids": ["python.dict_keys"], "prompt": "Explain hashability requirements for dictionary keys.", "expected_reasoning": "Keys must be hashable and immutable.", "rubric_steps": [{"criterion": "Explains hashability", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "python.comprehensions",
            "title": "List and Dictionary Comprehensions",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "python.comprehension_readability", "definition": "Comprehensions provide concise syntax for creating collections.", "weight": 1.5, "required": True, "reference_explanations": ["Comprehensions build new collections cleanly."], "prerequisite_ids": ["python.collections"], "misconceptions": [{"misconception_id": "python.comp.wrong", "example": "Comprehensions modify existing collections in place.", "correction": "Comprehensions return new collections."}]}
            ],
            "questions": [
                {"question_id": "python.comprehensions.q1", "target_concept_ids": ["python.comprehension_readability"], "kind": "initial", "prompt": "Does a list comprehension modify a list in place or return a new one?"}
            ],
            "challenges": [
                {"challenge_id": "python.comprehensions.c1", "target_concept_ids": ["python.comprehension_readability"], "prompt": "Write a comprehension to filter even numbers and explain its execution.", "expected_reasoning": "Evaluates expression over iterable with optional condition.", "rubric_steps": [{"criterion": "Explains comprehension semantics", "weight": 1.5}]}
            ]
        },
        {
            "topic_id": "python.exceptions",
            "title": "Exception Handling",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "python.try_except_else_finally", "definition": "Exception handling structures allow graceful error recovery with optional else and cleanup in finally.", "weight": 2.0, "required": True, "reference_explanations": ["try-except-else-finally manages exceptions and cleanup."], "prerequisite_ids": ["python.control_flow"], "misconceptions": [{"misconception_id": "python.finally.wrong", "example": "Finally block only executes if an exception occurs.", "correction": "Finally always executes."}]}
            ],
            "questions": [
                {"question_id": "python.exceptions.q1", "target_concept_ids": ["python.try_except_else_finally"], "kind": "initial", "prompt": "When does the 'finally' block execute in Python?"}
            ],
            "challenges": [
                {"challenge_id": "python.exceptions.c1", "target_concept_ids": ["python.try_except_else_finally"], "prompt": "Explain the role of else vs finally in exception handling.", "expected_reasoning": "Else runs if no exception; finally runs regardless.", "rubric_steps": [{"criterion": "Explains else and finally", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "python.object_oriented_programming",
            "title": "Object-Oriented Programming and Self",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "python.self_parameter", "definition": "The 'self' parameter refers to the specific instance upon which a method is called.", "weight": 2.5, "required": True, "reference_explanations": ["Instance methods receive the instance as self."], "prerequisite_ids": ["python.binding"], "misconceptions": [{"misconception_id": "python.self.wrong", "example": "Self is a reserved keyword built into Python syntax.", "correction": "Self is a conventional naming convention, not a keyword."}]}
            ],
            "questions": [
                {"question_id": "python.oop.q1", "target_concept_ids": ["python.self_parameter"], "kind": "initial", "prompt": "What does 'self' represent inside a Python class method?"}
            ],
            "challenges": [
                {"challenge_id": "python.oop.c1", "target_concept_ids": ["python.self_parameter"], "prompt": "Explain instance state encapsulation using self.", "expected_reasoning": "Binds methods to instance data.", "rubric_steps": [{"criterion": "Explains instance binding", "weight": 2.5}]}
            ]
        },
        {
            "topic_id": "python.modules",
            "title": "Modules and Packages",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "python.import_sys_path", "definition": "Python locates modules by searching sys.path directories.", "weight": 1.5, "required": True, "reference_explanations": ["Imports search sys.path."], "prerequisite_ids": [], "misconceptions": [{"misconception_id": "python.import.wrong", "example": "Python searches the entire hard drive for imported modules.", "correction": "Imports search sys.path."}]}
            ],
            "questions": [
                {"question_id": "python.modules.q1", "target_concept_ids": ["python.import_sys_path"], "kind": "initial", "prompt": "Where does Python look when you execute an import statement?"}
            ],
            "challenges": [
                {"challenge_id": "python.modules.c1", "target_concept_ids": ["python.import_sys_path"], "prompt": "Explain module resolution via sys.path.", "expected_reasoning": "Python checks sys.path entries sequentially.", "rubric_steps": [{"criterion": "Explains sys.path resolution", "weight": 1.5}]}
            ]
        }
    ],
    "sql": [
        {
            "topic_id": "sql.select_filter",
            "title": "SELECT and Filtering with WHERE",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "sql.where_filtering", "definition": "The WHERE clause filters rows prior to aggregation.", "weight": 2.0, "required": True, "reference_explanations": ["WHERE filters individual table rows."], "prerequisite_ids": [], "misconceptions": [{"misconception_id": "sql.where.wrong", "example": "WHERE filters grouped aggregate results.", "correction": "WHERE filters pre-aggregation rows; HAVING filters aggregates."}]}
            ],
            "questions": [
                {"question_id": "sql.select_filter.q1", "target_concept_ids": ["sql.where_filtering"], "kind": "initial", "prompt": "When is the WHERE clause evaluated in a SQL query lifecycle?"}
            ],
            "challenges": [
                {"challenge_id": "sql.select_filter.c1", "target_concept_ids": ["sql.where_filtering"], "prompt": "Explain row filtering order of execution.", "expected_reasoning": "Evaluated before grouping.", "rubric_steps": [{"criterion": "Explains row filtering order", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "sql.relational_model",
            "title": "Relational Model Fundamentals",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "sql.primary_key", "definition": "A primary key uniquely identifies each record in a relation.", "weight": 2.0, "required": True, "reference_explanations": ["Primary keys are unique and non-null."], "prerequisite_ids": [], "misconceptions": [{"misconception_id": "sql.pk.wrong", "example": "Primary keys can contain duplicate values.", "correction": "Primary keys must be unique."}]}
            ],
            "questions": [
                {"question_id": "sql.relational_model.q1", "target_concept_ids": ["sql.primary_key"], "kind": "initial", "prompt": "What constraints does a primary key enforce?"}
            ],
            "challenges": [
                {"challenge_id": "sql.relational_model.c1", "target_concept_ids": ["sql.primary_key"], "prompt": "Explain integrity guarantees of primary keys.", "expected_reasoning": "Uniqueness and not null.", "rubric_steps": [{"criterion": "Explains PK constraints", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "sql.sorting_limits",
            "title": "Sorting and Pagination",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "sql.order_by_execution", "definition": "ORDER BY executes near the end of query processing before LIMIT/OFFSET.", "weight": 1.5, "required": True, "reference_explanations": ["ORDER BY sorts result sets."], "prerequisite_ids": ["sql.where_filtering"], "misconceptions": [{"misconception_id": "sql.orderby.wrong", "example": "Tables in SQL have an inherent guaranteed physical row order without ORDER BY.", "correction": "SQL tables are unordered sets."}]}
            ],
            "questions": [
                {"question_id": "sql.sorting_limits.q1", "target_concept_ids": ["sql.order_by_execution"], "kind": "initial", "prompt": "Are SQL tables inherently ordered?"}
            ],
            "challenges": [
                {"challenge_id": "sql.sorting_limits.c1", "target_concept_ids": ["sql.order_by_execution"], "prompt": "Explain result set ordering.", "expected_reasoning": "Tables are sets; order requires ORDER BY.", "rubric_steps": [{"criterion": "Explains set unordered nature", "weight": 1.5}]}
            ]
        },
        {
            "topic_id": "sql.joins",
            "title": "JOIN Operations",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "sql.left_join", "definition": "A LEFT JOIN retains all rows from the left table and matching rows from the right table.", "weight": 2.5, "required": True, "reference_explanations": ["LEFT JOIN preserves left table rows with NULLs for unmatched right rows."], "prerequisite_ids": ["sql.where_filtering"], "misconceptions": [{"misconception_id": "sql.left_join.wrong", "example": "LEFT JOIN drops rows that have no match in the right table.", "correction": "LEFT JOIN keeps all left table rows."}]}
            ],
            "questions": [
                {"question_id": "sql.joins.q1", "target_concept_ids": ["sql.left_join"], "kind": "initial", "prompt": "What happens to unmatched rows in a LEFT JOIN?"}
            ],
            "challenges": [
                {"challenge_id": "sql.joins.c1", "target_concept_ids": ["sql.left_join"], "prompt": "Explain LEFT JOIN vs INNER JOIN semantics.", "expected_reasoning": "Preserves left side rows.", "rubric_steps": [{"criterion": "Explains preservation of left table", "weight": 2.5}]}
            ]
        },
        {
            "topic_id": "sql.aggregation",
            "title": "Aggregate Functions",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "sql.aggregates_nulls", "definition": "Standard aggregate functions ignore NULL values except COUNT(*).", "weight": 2.0, "required": True, "reference_explanations": ["SUM and AVG omit NULLs."], "prerequisite_ids": ["sql.where_filtering"], "misconceptions": [{"misconception_id": "sql.agg_null.wrong", "example": "SUM treats NULL as zero.", "correction": "SUM ignores NULLs."}]}
            ],
            "questions": [
                {"question_id": "sql.aggregation.q1", "target_concept_ids": ["sql.aggregates_nulls"], "kind": "initial", "prompt": "How do aggregate functions like SUM and AVG handle NULL values?"}
            ],
            "challenges": [
                {"challenge_id": "sql.aggregation.c1", "target_concept_ids": ["sql.aggregates_nulls"], "prompt": "Explain how NULLs affect AVG calculations.", "expected_reasoning": "NULL rows are omitted from count and sum.", "rubric_steps": [{"criterion": "Explains omission of NULLs", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "sql.subqueries",
            "title": "Subqueries and Correlated Subqueries",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "sql.correlated_subquery", "definition": "A correlated subquery references columns from the outer query and executes for each outer row.", "weight": 2.5, "required": True, "reference_explanations": ["Correlated subqueries depend on outer row values."], "prerequisite_ids": ["sql.where_filtering"], "misconceptions": [{"misconception_id": "sql.corr_sub.wrong", "example": "A correlated subquery executes only once independently.", "correction": "It executes per outer row."}]}
            ],
            "questions": [
                {"question_id": "sql.subqueries.q1", "target_concept_ids": ["sql.correlated_subquery"], "kind": "initial", "prompt": "How often does a correlated subquery execute relative to the outer query?"}
            ],
            "challenges": [
                {"challenge_id": "sql.subqueries.c1", "target_concept_ids": ["sql.correlated_subquery"], "prompt": "Explain execution flow of correlated subqueries.", "expected_reasoning": "Executed once per outer row evaluation.", "rubric_steps": [{"criterion": "Explains per-row execution", "weight": 2.5}]}
            ]
        },
        {
            "topic_id": "sql.constraints",
            "title": "Constraints and Validation",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "sql.foreign_key", "definition": "A foreign key enforces referential integrity between tables.", "weight": 2.0, "required": True, "reference_explanations": ["Foreign keys reference valid primary keys in parent tables."], "prerequisite_ids": ["sql.primary_key"], "misconceptions": [{"misconception_id": "sql.fk.wrong", "example": "Foreign keys allow inserting arbitrary orphan IDs.", "correction": "Foreign keys enforce referential integrity."}]}
            ],
            "questions": [
                {"question_id": "sql.constraints.q1", "target_concept_ids": ["sql.foreign_key"], "kind": "initial", "prompt": "What is the purpose of a foreign key constraint?"}
            ],
            "challenges": [
                {"challenge_id": "sql.constraints.c1", "target_concept_ids": ["sql.foreign_key"], "prompt": "Explain referential integrity enforcement.", "expected_reasoning": "Prevents orphan records.", "rubric_steps": [{"criterion": "Explains referential integrity", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "sql.normalization",
            "title": "Database Normalization",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "sql.third_normal_form", "definition": "Third Normal Form eliminates transitive dependencies where non-key attributes depend on other non-key attributes.", "weight": 2.0, "required": True, "reference_explanations": ["3NF removes transitive dependencies."], "prerequisite_ids": ["sql.primary_key"], "misconceptions": [{"misconception_id": "sql.3nf.wrong", "example": "Normalization means putting all data into a single wide table.", "correction": "Normalization decomposes tables to reduce redundancy."}]}
            ],
            "questions": [
                {"question_id": "sql.normalization.q1", "target_concept_ids": ["sql.third_normal_form"], "kind": "initial", "prompt": "What anomaly does Third Normal Form prevent?"}
            ],
            "challenges": [
                {"challenge_id": "sql.normalization.c1", "target_concept_ids": ["sql.third_normal_form"], "prompt": "Explain transitive dependency elimination in 3NF.", "expected_reasoning": "Removes non-key dependency.", "rubric_steps": [{"criterion": "Explains transitive dependency removal", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "sql.transactions",
            "title": "Transactions and ACID Properties",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "sql.acid_atomicity", "definition": "Atomicity ensures all operations in a transaction succeed or all are rolled back.", "weight": 2.5, "required": True, "reference_explanations": ["Transactions are all-or-nothing units of work."], "prerequisite_ids": [], "misconceptions": [{"misconception_id": "sql.atomicity.wrong", "example": "Partially successful transactions leave partial changes committed.", "correction": "Atomicity ensures rollbacks on partial failure."}]}
            ],
            "questions": [
                {"question_id": "sql.transactions.q1", "target_concept_ids": ["sql.acid_atomicity"], "kind": "initial", "prompt": "What does the Atomicity property guarantee in ACID?"}
            ],
            "challenges": [
                {"challenge_id": "sql.transactions.c1", "target_concept_ids": ["sql.acid_atomicity"], "prompt": "Explain transaction rollbacks on error.", "expected_reasoning": "All-or-nothing execution.", "rubric_steps": [{"criterion": "Explains all-or-nothing guarantee", "weight": 2.5}]}
            ]
        },
        {
            "topic_id": "sql.indexes",
            "title": "Indexes and Performance",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "sql.index_tradeoff", "definition": "Indexes speed up SELECT queries but add overhead to INSERT, UPDATE, and DELETE operations.", "weight": 2.0, "required": True, "reference_explanations": ["Indexes accelerate reads at the cost of write performance."], "prerequisite_ids": ["sql.primary_key"], "misconceptions": [{"misconception_id": "sql.index.wrong", "example": "Creating an index on every single column always maximizes overall database performance.", "correction": "Indexes slow down writes and consume storage."}]}
            ],
            "questions": [
                {"question_id": "sql.indexes.q1", "target_concept_ids": ["sql.index_tradeoff"], "kind": "initial", "prompt": "What is the performance trade-off of adding many indexes to a table?"}
            ],
            "challenges": [
                {"challenge_id": "sql.indexes.c1", "target_concept_ids": ["sql.index_tradeoff"], "prompt": "Explain read vs write performance tradeoffs with indexes.", "expected_reasoning": "Faster reads, slower writes.", "rubric_steps": [{"criterion": "Explains read/write tradeoff", "weight": 2.0}]}
            ]
        }
    ],
    "machine_learning": [
        {
            "topic_id": "machine_learning.learning_paradigms",
            "title": "Supervised and Unsupervised Learning",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "ml.supervised_vs_unsupervised", "definition": "Supervised learning uses labeled target data, whereas unsupervised learning finds structure in unlabeled data.", "weight": 2.0, "required": True, "reference_explanations": ["Supervised algorithms require ground truth labels."], "prerequisite_ids": [], "misconceptions": [{"misconception_id": "ml.sup.wrong", "example": "Clustering algorithms require explicit target labels during training.", "correction": "Clustering is unsupervised and uses no target labels."}]}
            ],
            "questions": [
                {"question_id": "machine_learning.learning_paradigms.q1", "target_concept_ids": ["ml.supervised_vs_unsupervised"], "kind": "initial", "prompt": "What is the primary difference in data requirements between supervised and unsupervised learning?"}
            ],
            "challenges": [
                {"challenge_id": "machine_learning.learning_paradigms.c1", "target_concept_ids": ["ml.supervised_vs_unsupervised"], "prompt": "Classify spam detection and customer segmentation into paradigms.", "expected_reasoning": "Spam is supervised; segmentation is unsupervised.", "rubric_steps": [{"criterion": "Correctly classifies paradigms", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "machine_learning.data_splitting",
            "title": "Training, Validation and Test Splits",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "ml.data_leakage", "definition": "Data leakage occurs when information from outside the training dataset is used to create the model, leading to overly optimistic evaluation.", "weight": 2.5, "required": True, "reference_explanations": ["Leakage invalidates generalization estimates."], "prerequisite_ids": [], "misconceptions": [{"misconception_id": "ml.leak.wrong", "example": "Fitting preprocessing transformers on the entire dataset before splitting has no effect on validation validity.", "correction": "Preprocessors must be fit only on training folds."}]}
            ],
            "questions": [
                {"question_id": "machine_learning.data_splitting.q1", "target_concept_ids": ["ml.data_leakage"], "kind": "initial", "prompt": "Why must normalization or TF-IDF fitting be done strictly after splitting train and test data?"}
            ],
            "challenges": [
                {"challenge_id": "machine_learning.data_splitting.c1", "target_concept_ids": ["ml.data_leakage"], "prompt": "Explain how data leakage causes overconfident test performance.", "expected_reasoning": "Test information leaks into training.", "rubric_steps": [{"criterion": "Explains leakage mechanism", "weight": 2.5}]}
            ]
        },
        {
            "topic_id": "machine_learning.preprocessing",
            "title": "Feature Engineering and Scaling",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "ml.feature_scaling", "definition": "Feature scaling ensures all features contribute equally to objective functions in models sensitive to feature magnitudes.", "weight": 2.0, "required": True, "reference_explanations": ["Scaling normalizes feature ranges."], "prerequisite_ids": [], "misconceptions": [{"misconception_id": "ml.scale.wrong", "example": "Tree-based models are highly sensitive to feature scaling.", "correction": "Decision trees are invariant to monotonic feature scaling."}]}
            ],
            "questions": [
                {"question_id": "machine_learning.preprocessing.q1", "target_concept_ids": ["ml.feature_scaling"], "kind": "initial", "prompt": "Do decision tree models require feature scaling?"}
            ],
            "challenges": [
                {"challenge_id": "machine_learning.preprocessing.c1", "target_concept_ids": ["ml.feature_scaling"], "prompt": "Explain why gradient descent benefits from feature scaling.", "expected_reasoning": "Prevents elongated loss contours.", "rubric_steps": [{"criterion": "Explains gradient descent contour impact", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "machine_learning.linear_regression",
            "title": "Linear Regression",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "ml.linear_regression_assumptions", "definition": "Linear regression assumes a linear relationship between features and target, homoscedasticity, and independence of errors.", "weight": 2.0, "required": True, "reference_explanations": ["Assumes linearity and additive errors."], "prerequisite_ids": [], "misconceptions": [{"misconception_id": "ml.linreg.wrong", "example": "Linear regression can model complex non-linear interactions without feature transformations.", "correction": "Standard linear regression assumes linearity."}]}
            ],
            "questions": [
                {"question_id": "machine_learning.linear_regression.q1", "target_concept_ids": ["ml.linear_regression_assumptions"], "kind": "initial", "prompt": "What key assumption does linear regression make about the relationship between variables?"}
            ],
            "challenges": [
                {"challenge_id": "machine_learning.linear_regression.c1", "target_concept_ids": ["ml.linear_regression_assumptions"], "prompt": "Explain linearity assumptions in regression.", "expected_reasoning": "Linearity in parameters.", "rubric_steps": [{"criterion": "Explains linearity in parameters", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "machine_learning.logistic_regression",
            "title": "Logistic Regression and Classification",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "ml.sigmoid_function", "definition": "Logistic regression applies the sigmoid function to linear combinations of features to output probabilities between 0 and 1.", "weight": 2.0, "required": True, "reference_explanations": ["Sigmoid maps real-valued scores to probabilities."], "prerequisite_ids": ["machine_learning.linear_regression"], "misconceptions": [{"misconception_id": "ml.logistic.wrong", "example": "Logistic regression is a clustering algorithm.", "correction": "Logistic regression is a classification algorithm."}]}
            ],
            "questions": [
                {"question_id": "machine_learning.logistic_regression.q1", "target_concept_ids": ["ml.sigmoid_function"], "kind": "initial", "prompt": "What is the purpose of the sigmoid function in logistic regression?"}
            ],
            "challenges": [
                {"challenge_id": "machine_learning.logistic_regression.c1", "target_concept_ids": ["ml.sigmoid_function"], "prompt": "Explain probability output mapping in logistic regression.", "expected_reasoning": "Sigmoid bounds output between 0 and 1.", "rubric_steps": [{"criterion": "Explains probability bounding", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "machine_learning.decision_trees",
            "title": "Decision Trees",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "ml.impurity_measures", "definition": "Decision trees split nodes by maximizing information gain or minimizing Gini impurity.", "weight": 2.0, "required": True, "reference_explanations": ["Splits are chosen using impurity reduction metrics."], "prerequisite_ids": [], "misconceptions": [{"misconception_id": "ml.tree.wrong", "example": "Decision trees never overfit if grown indefinitely without depth limits.", "correction": "Deep trees easily overfit training data."}]}
            ],
            "questions": [
                {"question_id": "machine_learning.decision_trees.q1", "target_concept_ids": ["ml.impurity_measures"], "kind": "initial", "prompt": "How does a decision tree algorithm decide where to make a split?"}
            ],
            "challenges": [
                {"challenge_id": "machine_learning.decision_trees.c1", "target_concept_ids": ["ml.impurity_measures"], "prompt": "Explain Gini impurity reduction.", "expected_reasoning": "Measures node purity.", "rubric_steps": [{"criterion": "Explains impurity reduction", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "machine_learning.evaluation_metrics",
            "title": "Model Evaluation Metrics",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "ml.precision_recall_tradeoff", "definition": "Precision measures exactness of positive predictions while recall measures completeness; tuning classification thresholds creates a trade-off between them.", "weight": 2.5, "required": True, "reference_explanations": ["Precision-recall tradeoff balances false positives and false negatives."], "prerequisite_ids": [], "misconceptions": [{"misconception_id": "ml.metrics.wrong", "example": "Accuracy is always the best metric for imbalanced classification datasets.", "correction": "Accuracy is misleading on imbalanced data."}]}
            ],
            "questions": [
                {"question_id": "machine_learning.evaluation_metrics.q1", "target_concept_ids": ["ml.precision_recall_tradeoff"], "kind": "initial", "prompt": "Why is accuracy a poor evaluation metric for severely imbalanced datasets?"}
            ],
            "challenges": [
                {"challenge_id": "machine_learning.evaluation_metrics.c1", "target_concept_ids": ["ml.precision_recall_tradeoff"], "prompt": "Explain precision vs recall tradeoff in medical diagnosis.", "expected_reasoning": "High recall minimizes missed diseases; precision minimizes false alarms.", "rubric_steps": [{"criterion": "Explains precision/recall tradeoff", "weight": 2.5}]}
            ]
        },
        {
            "topic_id": "machine_learning.overfitting_regularization",
            "title": "Overfitting and Regularization",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "ml.l2_regularization", "definition": "L2 regularization (Ridge) adds a penalty proportional to the sum of squared coefficients to prevent overfitting.", "weight": 2.5, "required": True, "reference_explanations": ["L2 penalizes large coefficient weights."], "prerequisite_ids": ["machine_learning.linear_regression"], "misconceptions": [{"misconception_id": "ml.reg.wrong", "example": "Regularization increases training error by making models fit training noise better.", "correction": "Regularization penalizes complexity to improve generalization."}]}
            ],
            "questions": [
                {"question_id": "machine_learning.overfitting_regularization.q1", "target_concept_ids": ["ml.l2_regularization"], "kind": "initial", "prompt": "How does L2 regularization discourage overfitting in linear models?"}
            ],
            "challenges": [
                {"challenge_id": "machine_learning.overfitting_regularization.c1", "target_concept_ids": ["ml.l2_regularization"], "prompt": "Explain coefficient shrinkage via Ridge regularization.", "expected_reasoning": "Penalizes squared weights.", "rubric_steps": [{"criterion": "Explains penalty mechanism", "weight": 2.5}]}
            ]
        },
        {
            "topic_id": "machine_learning.clustering",
            "title": "K-Means Clustering",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "ml.kmeans_centroids", "definition": "K-means clustering iteratively assigns points to the nearest cluster centroid and updates centroids as cluster means.", "weight": 2.0, "required": True, "reference_explanations": ["K-means alternates assignment and centroid update steps."], "prerequisite_ids": ["machine_learning.learning_paradigms"], "misconceptions": [{"misconception_id": "ml.kmeans.wrong", "example": "K-means requires no specification of the number of clusters K beforehand.", "correction": "K must be specified in advance."}]}
            ],
            "questions": [
                {"question_id": "machine_learning.clustering.q1", "target_concept_ids": ["ml.kmeans_centroids"], "kind": "initial", "prompt": "What parameter must be provided beforehand when running K-means clustering?"}
            ],
            "challenges": [
                {"challenge_id": "machine_learning.clustering.c1", "target_concept_ids": ["ml.kmeans_centroids"], "prompt": "Explain the iterative expectation-maximization steps in K-means.", "expected_reasoning": "Assignment and update steps.", "rubric_steps": [{"criterion": "Explains iterative convergence", "weight": 2.0}]}
            ]
        },
        {
            "topic_id": "machine_learning.cross_validation",
            "title": "Cross-Validation",
            "rubric_version": "1.0.0",
            "concepts": [
                {"concept_id": "ml.k_fold_cv", "definition": "K-fold cross-validation partitions data into K subsets, training on K-1 folds and validating on the remaining fold K times to produce robust performance estimates.", "weight": 2.5, "required": True, "reference_explanations": ["K-fold cross validation averages performance across K validation splits."], "prerequisite_ids": ["machine_learning.data_splitting"], "misconceptions": [{"misconception_id": "ml.cv.wrong", "example": "Cross-validation is used to train the final production model parameters directly.", "correction": "CV evaluates model stability and hyperparameter tuning."}]}
            ],
            "questions": [
                {"question_id": "machine_learning.cross_validation.q1", "target_concept_ids": ["ml.k_fold_cv"], "kind": "initial", "prompt": "What is the primary advantage of K-fold cross-validation over a single train-test split?"}
            ],
            "challenges": [
                {"challenge_id": "machine_learning.cross_validation.c1", "target_concept_ids": ["ml.k_fold_cv"], "prompt": "Explain robust performance estimation using K folds.", "expected_reasoning": "Uses all data for training and validation across folds.", "rubric_steps": [{"criterion": "Explains multi-fold evaluation", "weight": 2.5}]}
            ]
        }
    ]
}

def main():
    for subject_id, topics in TOPICS_DATA.items():
        subject_dir = os.path.join("knowledge_base", "subjects", subject_id)
        os.makedirs(subject_dir, exist_ok=True)
        for t in topics:
            topic_id = t["topic_id"]
            filename = topic_id.split(".")[-1] + ".json"
            filepath = os.path.join(subject_dir, filename)
            payload = {
                "schema_version": "1.0.0",
                "content_version": "1.0.0",
                "subject_id": subject_id,
                "topic_id": topic_id,
                "title": t["title"],
                "rubric_version": t["rubric_version"],
                "status": "reviewed",
                "concepts": t["concepts"],
                "questions": t["questions"],
                "challenges": t["challenges"]
            }
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=4)
    print("Successfully generated all 30 topic JSON files across Python, SQL, and Machine Learning!")

if __name__ == "__main__":
    main()

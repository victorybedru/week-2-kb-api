# Query Optimization Report

## 1. Introduction

This report demonstrates query optimization in the Knowledge Base API using Django ORM. The objective was to reduce unnecessary database queries when retrieving documents and their related authors, categories, and tags.

## 2. Unoptimized Implementation

The initial implementation retrieved documents without optimizing related database relationships.

When displaying 100 documents, Django executed separate queries to retrieve related authors, categories, and tags.

**Debug Toolbar result:**
- Total queries: 301
- SQL execution time: 325.21 ms

This resulted in repeated database queries, commonly known as the N+1 query problem.

## 3. Optimized Implementation

The optimized implementation used two Django ORM methods:

- `select_related("author", "category")`: Uses SQL JOINs to retrieve foreign-key relationships.
- `prefetch_related("tags")`: Retrieves many-to-many relationships using a separate bulk query.

**Debug Toolbar result:**
- Total queries: 2
- SQL execution time: 15.96 ms

## 4. Results Comparison

| Metric | Unoptimized | Optimized |
|---|---:|---:|
| Number of documents | 100 | 100 |
| Database queries | 301 | 2 |
| SQL execution time | 325.21 ms | 15.96 ms |

### Query Reduction

Percentage reduction:

\[
\frac{301-2}{301}\times100=99.34\%
\]

The optimized implementation reduced database queries by approximately **99.34%**.

## 5. Conclusion

The experiment demonstrates how Django ORM relationship-loading methods improve database efficiency.

Using `select_related()` and `prefetch_related()` significantly reduced repeated database queries while retrieving the same document information.

## 6. Evidence

Debug Toolbar screenshots:

- `screenshots/debug-toolbar/unoptimized-queries.png`
- `screenshots/debug-toolbar/optimized-queries.png`
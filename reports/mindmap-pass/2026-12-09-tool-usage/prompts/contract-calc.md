Return ONE JSON object with exactly these keys, and nothing else:
- "metaTitle": string, 60 characters or fewer, contains the primary keyword.
- "metaDescription": string, 160 characters or fewer.
- "introText": string. Two paragraphs separated by "\n\n". Paragraph one opens with a short, complete sentence that directly answers the row's reader question and carries a figure with its unit. Paragraph two is a worked example using ONLY figures from the fact list. Do not add a tee-up unless it fits naturally.
- "howItWorks": string. Three to four paragraphs separated by "\n\n". Explains how the calculator works, using ONLY figures from the fact list. Markdown links only to the internal routes and external URLs listed in the prompt.
- "howItWorksHeading": string, exactly the heading given in the prompt.
- "sections": array of objects {"heading": string, "body": string}, exactly the headings given in the prompt, in order, each heading used verbatim. Each body is blocks separated by "\n\n". A block is a paragraph, a GitHub pipe table (header row, |---| separator, rows, one block, no blank lines inside) or a list. Use ONLY figures from the fact list. When the prompt supplies a table, include it exactly with those values.
- "reviewerNote": object {"label": "Publisher's Take", "note": string}. The note is exactly 2 sentences of 30 to 55 words in all, blunt practical practitioner voice with natural contractions, specific to this page's rules or tradeoffs, using only facts in the fact list. No em-dashes, no hyphen used as a dash, no "not X, but Y" closer, no career anecdote.
- "faqs": array of objects {"question": string, "answer": string}. Use the questions given in the prompt, verbatim, in order. Each answer is two to four short sentences and leads with the direct answer.
- "commonMistakes": array of 3 to 4 strings (one sentence each) ONLY when the prompt asks for it; otherwise omit the key.
Headings inside bodies are not used. Never claim a personal experience outside _experience.md. Never write "we tested", "in our testing", or any tested-format claim: these pages are calculated and modeled. Visible attribution for original work uses the exact kind the prompt gives ("In our internal modeling, we ...").
No sentence may hold more than three figures (a figure = any $ amount, %, year or month count, or ratio): split long worked-example sentences, stating the terms in one sentence and the results in the next. Table cells are exempt.
Plain text only in every string: no HTML, no em-dashes, no emoji. Do not write the words "walk away" as a heading; use the phrasing the prompt supplies.


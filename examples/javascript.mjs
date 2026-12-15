import { SportskeedaClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SportskeedaClient({ apiKey });

  const wikiOptions = await client.wikiOptions({  });
  console.log("wikiOptions", wikiOptions);
  const quizCategories = await client.quizCategories({  });
  console.log("quizCategories", quizCategories);

import { SportskeedaClient } from "../src/index.js";

const client = new SportskeedaClient({ apiKey: "test-key" });
void client.collegeBasketballSchedule({"date": "sample", "season": 1});
void client.request("sportskeeda-college-basketball-schedule", {"date": "sample", "season": 1});
const streamResponse: Promise<Response> = client.request("sportskeeda-college-basketball-schedule", {"date": "sample", "season": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("sportskeeda-college-basketball-schedule", {"date": "sample", "season": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.collegeBasketballSchedule({"date": "sample", "season": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("sportskeeda-college-basketball-schedule", {"date": "sample", "season": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("sportskeeda-college-basketball-schedule", {"date": "sample", "season": 1}, { responseType: "text" });
void rawText;


void client.article();
void client.request("sportskeeda-article");
// @ts-expect-error The selected operation requires its documented params.
void client.collegeBasketballSchedule();

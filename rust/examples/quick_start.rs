use crawlora_sportskeeda::{
    Client, ModelPublicnewsSportskeedaWikiOptionsResponseDoc, SportskeedaWikiOptionsParams,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.sportskeeda.wiki_options(Default::default()).await?;
    let data: ModelPublicnewsSportskeedaWikiOptionsResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}

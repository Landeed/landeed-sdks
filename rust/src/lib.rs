#![doc = include_str!("../README.md")]

#[allow(clippy::all, unused_imports)]
mod generated;

pub use generated::*;
pub use reqwest;

use std::time::Duration;

/// The production API's base URL.
pub const BASE_URL: &str = "https://api.landeed.com/api/v1/developer";

/// Why [`Client::with_token`] could not build a client.
#[derive(Debug)]
pub enum ClientBuildError {
    /// The token holds characters an HTTP header can't carry.
    InvalidToken,
    /// The HTTP client could not be built, for example when its TLS backend fails to start.
    Http(reqwest::Error),
}

impl std::fmt::Display for ClientBuildError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        match self {
            Self::InvalidToken => f.write_str("the token is not a valid HTTP header value"),
            Self::Http(error) => write!(f, "could not build the HTTP client: {error}"),
        }
    }
}

impl std::error::Error for ClientBuildError {
    fn source(&self) -> Option<&(dyn std::error::Error + 'static)> {
        match self {
            Self::InvalidToken => None,
            Self::Http(error) => Some(error),
        }
    }
}

impl Client {
    /// A client that sends `token` as `Authorization: Bearer <token>` on every request: an API
    /// key for the records endpoints, or a session token for the account endpoints.
    ///
    /// Requests time out after 5 minutes, so a call that waits for a document can finish.
    /// For other settings, build a [`reqwest::Client`] and pass it to [`Client::new_with_client`].
    pub fn with_token(baseurl: &str, token: &str) -> Result<Self, ClientBuildError> {
        let mut authorization = reqwest::header::HeaderValue::from_str(&format!("Bearer {token}"))
            .map_err(|_| ClientBuildError::InvalidToken)?;
        authorization.set_sensitive(true);
        let mut headers = reqwest::header::HeaderMap::new();
        headers.insert(reqwest::header::AUTHORIZATION, authorization);
        let client = reqwest::Client::builder()
            .default_headers(headers)
            .connect_timeout(Duration::from_secs(15))
            .timeout(Duration::from_secs(300))
            .build()
            .map_err(ClientBuildError::Http)?;
        Ok(Self::new_with_client(baseurl, client))
    }
}

// Hand-written; everything under Generated/ comes from scripts/generate.sh.
#nullable enable
using System;
using System.Collections.Generic;
using System.Net.Http;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.Kiota.Abstractions;
using Microsoft.Kiota.Abstractions.Authentication;
using Microsoft.Kiota.Http.HttpClientLibrary;

namespace Landeed
{
    /// <summary>Builds a <see cref="LandeedClient"/> for the Landeed Developer API.</summary>
    public static class LandeedClientFactory
    {
        /// <summary>The production API's base URL.</summary>
        public const string DefaultBaseUrl = "https://api.landeed.com/api/v1/developer";

        /// <summary>
        /// Creates a client that sends <paramref name="token"/> as <c>Authorization: Bearer</c> on every
        /// request: an API key for the records endpoints, or a session token for the account endpoints.
        /// Without a token the client sends no Authorization header, which is all the catalogue
        /// endpoints need.
        /// </summary>
        /// <param name="token">An API key or a session token, or null for the catalogue endpoints.</param>
        /// <param name="httpClient">An <see cref="HttpClient"/> to send requests with; Kiota's default when null.</param>
        /// <param name="baseUrl">The API's base URL; <see cref="DefaultBaseUrl"/> when null.</param>
        public static LandeedClient Create(string? token = null, HttpClient? httpClient = null, string? baseUrl = null)
        {
            IAuthenticationProvider auth = string.IsNullOrEmpty(token)
                ? new AnonymousAuthenticationProvider()
                : new BaseBearerTokenAuthenticationProvider(new StaticTokenProvider(token!));
            var adapter = new HttpClientRequestAdapter(auth, httpClient: httpClient)
            {
                BaseUrl = (baseUrl ?? DefaultBaseUrl).TrimEnd('/'),
            };
            return new LandeedClient(adapter);
        }

        private sealed class StaticTokenProvider : IAccessTokenProvider
        {
            private readonly string _token;

            public StaticTokenProvider(string token) => _token = token;

            public AllowedHostsValidator AllowedHostsValidator { get; } = new AllowedHostsValidator();

            public Task<string> GetAuthorizationTokenAsync(
                Uri uri,
                Dictionary<string, object>? additionalAuthenticationContext = null,
                CancellationToken cancellationToken = default) => Task.FromResult(_token);
        }
    }
}

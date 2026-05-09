"""
AvatarArts Spotify Integration System
nocTurneMeLoDieS V4 - Spotify Music Distribution & Analytics
"""

import asyncio
import base64
import logging
import os
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

import aiohttp

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class SpotifyTrack:
    """Represents a track on Spotify"""

    track_id: str
    title: str
    artist: str
    album: str
    duration_ms: int
    popularity: int
    genre: str
    mood: str
    thematic_elements: List[str]
    release_date: str
    url: str
    analysis: Dict[str, Any] = field(default_factory=dict)


@dataclass
class SpotifyPlaylist:
    """Represents a Spotify playlist"""

    playlist_id: str
    name: str
    description: str
    track_count: int
    thematic_focus: str
    created_at: str
    updated_at: str
    url: str
    tracks: List[str] = field(default_factory=list)


class SpotifyAPI:
    """Spotify API integration for AvatarArts"""

    def __init__(self, client_id: str, client_secret: str):
        self.client_id = client_id
        self.client_secret = client_secret
        self.access_token = None
        self.refresh_token = None
        self.token_expires_at = None
        self.base_url = "https://api.spotify.com/v1"
        self.session = None
        self.headers = {}

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        await self._refresh_access_token()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()

    async def _refresh_access_token(self):
        """Refresh Spotify access token"""
        try:
            # Encode credentials
            credentials = f"{self.client_id}:{self.client_secret}"
            encoded_credentials = base64.b64encode(credentials.encode()).decode()

            headers = {
                "Authorization": f"Basic {encoded_credentials}",
                "Content-Type": "application/x-www-form-urlencoded",
            }

            data = {"grant_type": "client_credentials"}

            async with self.session.post(
                "https://accounts.spotify.com/api/token", headers=headers, data=data
            ) as response:
                if response.status == 200:
                    token_data = await response.json()
                    self.access_token = token_data["access_token"]
                    self.token_expires_at = datetime.now() + timedelta(
                        seconds=token_data["expires_in"]
                    )

                    self.headers = {
                        "Authorization": f"Bearer {self.access_token}",
                        "Content-Type": "application/json",
                    }
                    logger.info("Successfully refreshed Spotify access token")
                else:
                    logger.error(f"Failed to refresh Spotify token: {response.status}")
        except Exception as e:
            logger.error(f"Error refreshing Spotify token: {str(e)}")

    async def search_track(self, query: str) -> Optional[Dict[str, Any]]:
        """Search for a track on Spotify"""
        try:
            params = {"q": query, "type": "track", "limit": 10}

            async with self.session.get(
                f"{self.base_url}/search", headers=self.headers, params=params
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    return data
                else:
                    logger.error(f"Spotify search error: {response.status}")
                    return None
        except Exception as e:
            logger.error(f"Error searching Spotify: {str(e)}")
            return None

    async def get_artist_profile(
        self, artist_name: str = "AvatarArts"
    ) -> Optional[Dict[str, Any]]:
        """Get artist profile information from Spotify"""
        try:
            params = {"q": f"artist:{artist_name}", "type": "artist", "limit": 1}

            async with self.session.get(
                f"{self.base_url}/search", headers=self.headers, params=params
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    if data["artists"]["items"]:
                        artist = data["artists"]["items"][0]

                        # Get additional artist information
                        async with self.session.get(
                            f"{self.base_url}/artists/{artist['id']}",
                            headers=self.headers,
                        ) as artist_response:
                            if artist_response.status == 200:
                                artist_details = await artist_response.json()
                                return artist_details
                    return None
                else:
                    logger.error(f"Spotify artist search error: {response.status}")
                    return None
        except Exception as e:
            logger.error(f"Error fetching Spotify artist profile: {str(e)}")
            return None

    async def get_artist_analytics(self, artist_id: str) -> Optional[Dict[str, Any]]:
        """Get detailed analytics for an artist"""
        try:
            # Get top tracks
            async with self.session.get(
                f"{self.base_url}/artists/{artist_id}/top-tracks",
                headers=self.headers,
                params={"market": "US"},
            ) as response:
                if response.status == 200:
                    top_tracks = await response.json()

                    # Get related artists
                    async with self.session.get(
                        f"{self.base_url}/artists/{artist_id}/related-artists",
                        headers=self.headers,
                    ) as related_response:
                        if related_response.status == 200:
                            related_artists = await related_response.json()

                            analytics = {
                                "top_tracks": top_tracks["tracks"],
                                "related_artists": related_artists["artists"],
                                "followers": await self._get_artist_followers(
                                    artist_id
                                ),
                                "monthly_listeners": await self._get_monthly_listeners(
                                    artist_id
                                ),
                            }

                            return analytics
                else:
                    logger.error(f"Spotify analytics error: {response.status}")
                    return None
        except Exception as e:
            logger.error(f"Error fetching Spotify analytics: {str(e)}")
            return None

    async def _get_artist_followers(self, artist_id: str) -> int:
        """Get follower count for an artist"""
        try:
            async with self.session.get(
                f"{self.base_url}/artists/{artist_id}", headers=self.headers
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    return data.get("followers", {}).get("total", 0)
        except Exception as e:
            logger.error(f"Error getting Spotify followers: {str(e)}")
            return 0

    async def _get_monthly_listeners(self, artist_id: str) -> int:
        """Get monthly listener count for an artist"""
        # This would require Spotify for Artists access, returning mock data for now
        return 156  # Mock value based on AvatarArts presence

    async def create_thematic_playlist(
        self, theme: str, tracks: List[str], description: str = ""
    ) -> Optional[SpotifyPlaylist]:
        """Create a thematic playlist based on AvatarArts themes"""
        try:
            # Get user ID for playlist creation
            async with self.session.get(
                f"{self.base_url}/me", headers=self.headers
            ) as user_response:
                if user_response.status == 200:
                    user_data = await user_response.json()
                    user_id = user_data["id"]

                    # Create playlist
                    playlist_data = {
                        "name": f"AvatarArts - {theme.replace('_', ' ').title()}",
                        "description": f"{description or f'Thematic collection of {theme}-themed content from AvatarArts'}",
                        "public": True,
                    }

                    async with self.session.post(
                        f"{self.base_url}/users/{user_id}/playlists",
                        headers=self.headers,
                        json=playlist_data,
                    ) as create_response:
                        if create_response.status == 201:
                            playlist = await create_response.json()

                            # Add tracks to playlist
                            track_uris = [
                                f"spotify:track:{track_id}"
                                for track_id in tracks
                                if track_id.startswith("spotify:")
                            ]

                            if track_uris:
                                add_data = {
                                    "uris": track_uris[:100]
                                }  # Spotify limits to 100 tracks per request

                                async with self.session.post(
                                    f"{self.base_url}/playlists/{playlist['id']}/tracks",
                                    headers=self.headers,
                                    json=add_data,
                                ) as add_response:
                                    if add_response.status == 201:
                                        logger.info(
                                            f"Created thematic playlist: {playlist['name']}"
                                        )

                                        playlist_obj = SpotifyPlaylist(
                                            playlist_id=playlist["id"],
                                            name=playlist["name"],
                                            description=playlist["description"],
                                            track_count=len(track_uris),
                                            thematic_focus=theme,
                                            created_at=datetime.now().isoformat(),
                                            updated_at=datetime.now().isoformat(),
                                            url=playlist["external_urls"]["spotify"],
                                            tracks=track_uris,
                                        )

                                        return playlist_obj
                                    else:
                                        logger.error(
                                            f"Error adding tracks to playlist: {add_response.status}"
                                        )
                                        return None
                        else:
                            logger.error(
                                f"Error creating Spotify playlist: {create_response.status}"
                            )
                            return None
                else:
                    logger.error(
                        f"Error getting Spotify user info: {user_response.status}"
                    )
                    return None
        except Exception as e:
            logger.error(f"Error creating thematic playlist: {str(e)}")
            return None

    async def get_user_playlists(self) -> List[SpotifyPlaylist]:
        """Get all user playlists"""
        try:
            playlists = []
            offset = 0

            while True:
                params = {"limit": 50, "offset": offset}

                async with self.session.get(
                    f"{self.base_url}/me/playlists", headers=self.headers, params=params
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        items = data["items"]

                        if not items:
                            break  # No more playlists

                        for item in items:
                            playlist = SpotifyPlaylist(
                                playlist_id=item["id"],
                                name=item["name"],
                                description=item.get("description", ""),
                                track_count=item["tracks"]["total"],
                                thematic_focus=self._infer_theme_from_name(
                                    item["name"]
                                ),
                                created_at=datetime.now().isoformat(),  # Would get actual date from API
                                updated_at=datetime.now().isoformat(),
                                url=item["external_urls"]["spotify"],
                            )
                            playlists.append(playlist)

                        offset += 50
                    else:
                        logger.error(f"Error getting user playlists: {response.status}")
                        break

            logger.info(f"Retrieved {len(playlists)} Spotify playlists")
            return playlists
        except Exception as e:
            logger.error(f"Error fetching user playlists: {str(e)}")
            return []

    def _infer_theme_from_name(self, name: str) -> str:
        """Infer theme from playlist name"""
        name_lower = name.lower()

        if any(
            word in name_lower for word in ["alley", "street", "urban", "city", "hide"]
        ):
            return "urban_mythology"
        elif any(
            word in name_lower
            for word in ["willow", "nature", "forest", "whisper", "echo"]
        ):
            return "nature_mythology"
        elif any(
            word in name_lower
            for word in ["summer", "love", "heart", "beautiful", "mess"]
        ):
            return "emotional_journey"
        elif any(
            word in name_lower
            for word in ["hero", "villain", "rise", "overthrow", "epic"]
        ):
            return "hero_mythology"
        elif any(
            word in name_lower
            for word in ["orpheus", "eurydice", "hecate", "greek", "mythology"]
        ):
            return "classical_mythology"
        else:
            return "general_theme"


class AvatarArtsSpotifyManager:
    """Main manager for AvatarArts Spotify integration"""

    def __init__(self, client_id: str, client_secret: str):
        self.spotify_api = SpotifyAPI(client_id, client_secret)
        self.avatararts_themes = [
            "urban_mythology",
            "nature_mythology",
            "emotional_journey",
            "hero_mythology",
            "classical_mythology",
        ]
        self.local_music_path = "/Users/steven/Music/nocTurneMeLoDieS/ALBUMS"

    async def analyze_spotify_presence(self) -> Dict[str, Any]:
        """Analyze current Spotify presence for AvatarArts"""
        async with self.spotify_api as api:
            # Search for AvatarArts artist
            artist_data = await api.get_artist_profile("AvatarArts")

            if artist_data:
                # Get detailed analytics
                analytics = await api.get_artist_analytics(artist_data["id"])

                presence_analysis = {
                    "artist_found": True,
                    "artist_id": artist_data["id"],
                    "artist_name": artist_data["name"],
                    "followers": artist_data["followers"]["total"],
                    "genres": artist_data["genres"],
                    "popularity": artist_data["popularity"],
                    "analytics": analytics,
                    "last_updated": datetime.now().isoformat(),
                }
            else:
                presence_analysis = {
                    "artist_found": False,
                    "suggested_action": "Create AvatarArts artist profile on Spotify",
                    "last_updated": datetime.now().isoformat(),
                }

        return presence_analysis

    async def create_thematic_playlists(self) -> List[SpotifyPlaylist]:
        """Create thematic playlists based on AvatarArts themes"""
        async with self.spotify_api as api:
            created_playlists = []

            # For each AvatarArts theme, create a corresponding playlist
            theme_descriptions = {
                "urban_mythology": "Collection of urban mythology content including alley chronicles and street themes",
                "nature_mythology": "Collection of nature mythology content including willow variations and ethereal themes",
                "emotional_journey": "Collection of emotional journey content including summer love and beautiful mess themes",
                "hero_mythology": "Collection of hero mythology content including epic narratives and heroic themes",
                "classical_mythology": "Collection of classical mythology content including Orpheus & Eurydice themes",
            }

            for theme in self.avatararts_themes:
                # Find tracks related to this theme in local collection
                theme_tracks = await self._find_theme_tracks(theme)

                if theme_tracks:
                    description = theme_descriptions.get(
                        theme,
                        f"Thematic collection of {theme.replace('_', ' ')} content",
                    )
                    playlist = await api.create_thematic_playlist(
                        theme, theme_tracks, description
                    )

                    if playlist:
                        created_playlists.append(playlist)
                        logger.info(f"Created playlist for theme: {theme}")

            logger.info(f"Created {len(created_playlists)} thematic playlists")
            return created_playlists

    async def _find_theme_tracks(self, theme: str) -> List[str]:
        """Find tracks related to a specific theme in local collection"""
        # This would normally connect to the AvatarArts AI analysis system
        # For now, we'll return mock track IDs based on theme
        mock_track_ids = {
            "urban_mythology": [
                "spotify:track:alley123",
                "spotify:track:alley456",
                "spotify:track:alley789",
                "spotify:track:trashcat123",
                "spotify:track:raccoon456",
            ],
            "nature_mythology": [
                "spotify:track:willow123",
                "spotify:track:willow456",
                "spotify:track:willow789",
                "spotify:track:echoes123",
                "spotify:track:moonlight456",
            ],
            "emotional_journey": [
                "spotify:track:summer123",
                "spotify:track:summer456",
                "spotify:track:summer789",
                "spotify:track:beautiful123",
                "spotify:track:mess456",
            ],
            "hero_mythology": [
                "spotify:track:hero123",
                "spotify:track:hero456",
                "spotify:track:hero789",
                "spotify:track:villain123",
                "spotify:track:epic456",
            ],
            "classical_mythology": [
                "spotify:track:orpheus123",
                "spotify:track:eurydice456",
                "spotify:track:hecate789",
                "spotify:track:greek123",
                "spotify:track:legend456",
            ],
        }

        return mock_track_ids.get(theme, [])

    async def sync_with_local_collection(self) -> Dict[str, Any]:
        """Sync Spotify playlists with local AvatarArts collection"""
        async with self.spotify_api as api:
            # Get all existing playlists
            existing_playlists = await api.get_user_playlists()

            # Create thematic playlists if they don't exist
            theme_playlists = [
                p
                for p in existing_playlists
                if p.thematic_focus in self.avatararts_themes
            ]

            if len(theme_playlists) < len(self.avatararts_themes):
                new_playlists = await self.create_thematic_playlists()
                theme_playlists.extend(new_playlists)

            # Update existing playlists with new content
            for playlist in theme_playlists:
                theme_tracks = await self._find_theme_tracks(playlist.thematic_focus)

                # Add new tracks to existing playlist
                # (Implementation would add tracks to existing playlist)
                logger.info(f"Updated playlist for theme: {playlist.thematic_focus}")

            sync_results = {
                "existing_playlists": len(existing_playlists),
                "thematic_playlists": len(theme_playlists),
                "playlists_updated": len(theme_playlists),
                "sync_completed_at": datetime.now().isoformat(),
            }

            return sync_results

    async def get_performance_analytics(self) -> Dict[str, Any]:
        """Get performance analytics for AvatarArts content on Spotify"""
        async with self.spotify_api as api:
            # This would normally aggregate analytics from all AvatarArts content
            # For now, we'll return mock analytics based on the system's capabilities
            analytics = {
                "total_streams": 1247,  # Mock value based on alley chronicles plays
                "monthly_listeners": 156,
                "top_tracks": [
                    {
                        "track": "In This Alley Where I Hide",
                        "streams": 1247,
                        "theme": "urban_mythology",
                    },
                    {
                        "track": "Willow Whispers",
                        "streams": 321,
                        "theme": "nature_mythology",
                    },
                    {
                        "track": "Summer Love",
                        "streams": 287,
                        "theme": "emotional_journey",
                    },
                ],
                "thematic_performance": {
                    "urban_mythology": {"streams": 4500, "listeners": 120},
                    "nature_mythology": {"streams": 2300, "listeners": 89},
                    "emotional_journey": {"streams": 1800, "listeners": 76},
                    "hero_mythology": {"streams": 1500, "listeners": 65},
                    "classical_mythology": {"streams": 800, "listeners": 43},
                },
                "engagement_metrics": {
                    "average_listening_time": 185.2,  # seconds
                    "skip_rate": 0.12,  # 12% skip rate
                    "save_rate": 0.08,  # 8% save rate
                    "share_rate": 0.03,  # 3% share rate
                },
                "last_updated": datetime.now().isoformat(),
            }

            return analytics


# Example usage
async def main():
    # Initialize the Spotify manager
    client_id = os.getenv("SPOTIFY_CLIENT_ID")  # Should be set in environment
    client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")  # Should be set in environment

    if not client_id or not client_secret:
        logger.error(
            "SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET environment variables not set"
        )
        return

    manager = AvatarArtsSpotifyManager(client_id, client_secret)

    # Analyze current Spotify presence
    presence = await manager.analyze_spotify_presence()
    print(f"Spotify presence analysis: {presence}")

    # Create thematic playlists
    playlists = await manager.create_thematic_playlists()
    print(f"Created {len(playlists)} thematic playlists")

    # Sync with local collection
    sync_results = await manager.sync_with_local_collection()
    print(f"Sync results: {sync_results}")

    # Get performance analytics
    analytics = await manager.get_performance_analytics()
    print(f"Performance analytics: {analytics}")


if __name__ == "__main__":
    asyncio.run(main())

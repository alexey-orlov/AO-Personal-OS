-- Folder Opener: opens aofolder:<path> links in Finder.
-- <path> is percent-encoded and relative to the SoftServe OneDrive root
-- (~/Library/CloudStorage/OneDrive-SoftServe,Inc/). Only an existing folder
-- under that root opens; any other link is ignored, so a web page can do no
-- more with this scheme than open a Finder window on one of those folders.
use AppleScript version "2.4"
use framework "Foundation"
use scripting additions

property rootRel : "Library/CloudStorage/OneDrive-SoftServe,Inc/"

on open location theURL
	set u to current application's NSString's stringWithString:theURL
	if not ((u's lowercaseString()'s hasPrefix:"aofolder:") as boolean) then return
	set decoded to (u's substringFromIndex:9)'s stringByRemovingPercentEncoding()
	if decoded is missing value then return
	set rel to decoded as text
	if rel starts with "//" then
		if (length of rel) < 3 then return
		set rel to text 3 thru -1 of rel
	end if
	if rel is "" or rel starts with "/" or rel contains ".." then return
	set fullPath to (POSIX path of (path to home folder)) & rootRel & rel
	set fm to current application's NSFileManager's defaultManager()
	set {found, isDir} to fm's fileExistsAtPath:fullPath isDirectory:(reference)
	if not ((found as boolean) and (isDir as boolean)) then return
	do shell script "open " & quoted form of fullPath
end open location

on run
	-- Started by hand: nothing to do. The app only answers aofolder: links.
end run
